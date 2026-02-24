from flask import Flask, request, Response
import qrcode
import io
import base64

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>QRコード生成</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: #f5f5f7;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }}
        .card {{
            background: white;
            border-radius: 16px;
            padding: 40px;
            width: 100%;
            max-width: 480px;
            box-shadow: 0 4px 24px rgba(0,0,0,0.08);
        }}
        h1 {{
            font-size: 22px;
            font-weight: 600;
            color: #1d1d1f;
            margin-bottom: 24px;
            text-align: center;
        }}
        form {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}
        input[type="url"] {{
            width: 100%;
            padding: 12px 16px;
            border: 1.5px solid #d1d1d6;
            border-radius: 10px;
            font-size: 15px;
            outline: none;
            transition: border-color 0.2s;
        }}
        input[type="url"]:focus {{ border-color: #0071e3; }}
        button {{
            padding: 12px;
            background: #0071e3;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 15px;
            font-weight: 500;
            cursor: pointer;
            transition: background 0.2s;
        }}
        button:hover {{ background: #0077ed; }}
        .qr-section {{
            margin-top: 28px;
            text-align: center;
        }}
        .qr-section img {{
            width: 220px;
            height: 220px;
            border: 1px solid #e5e5ea;
            border-radius: 12px;
            padding: 8px;
        }}
        .download-btn {{
            display: inline-block;
            margin-top: 16px;
            padding: 10px 24px;
            background: #34c759;
            color: white;
            border-radius: 8px;
            text-decoration: none;
            font-size: 14px;
            font-weight: 500;
        }}
        .url-label {{
            font-size: 13px;
            color: #6e6e73;
            margin-top: 10px;
            word-break: break-all;
        }}
        .error {{
            color: #ff3b30;
            font-size: 14px;
            margin-top: 8px;
        }}
    </style>
</head>
<body>
    <div class="card">
        <h1>QRコード生成</h1>
        <form method="get" action="/">
            <input type="url" name="url" placeholder="https://example.com" value="{url}" required autofocus>
            <button type="submit">QRコードを生成</button>
        </form>
        {error}
        {result}
    </div>
</body>
</html>"""


def generate_qr_base64(url):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode("utf-8")


@app.route("/")
def index():
    url = request.args.get("url", "").strip()
    error_html = ""
    result_html = ""

    if url:
        try:
            b64 = generate_qr_base64(url)
            result_html = f"""
            <div class="qr-section">
                <img src="data:image/png;base64,{b64}" alt="QRコード">
                <br>
                <a class="download-btn" href="data:image/png;base64,{b64}" download="qrcode.png">ダウンロード</a>
                <p class="url-label">{url}</p>
            </div>"""
        except Exception as e:
            error_html = f'<p class="error">エラー: {e}</p>'

    html = HTML_TEMPLATE.format(url=url, error=error_html, result=result_html)
    return Response(html, mimetype="text/html")


@app.route("/api/qr")
def api_qr():
    """QRコード画像をPNGで返すAPI"""
    url = request.args.get("url", "").strip()
    if not url:
        return Response("url parameter is required", status=400)
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        buffer.seek(0)
        return Response(buffer.read(), mimetype="image/png")
    except Exception as e:
        return Response(str(e), status=500)
