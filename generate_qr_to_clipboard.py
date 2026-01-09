#!/usr/bin/env python3
"""
URLからQRコードを生成してクリップボードにコピーするスクリプト
"""

import sys
import qrcode
import io
from PIL import Image
import subprocess


def generate_qr_code(url):
    """URLからQRコードを生成"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    return img


def copy_to_clipboard(image):
    """画像をクリップボードにコピー"""
    # 画像をPNG形式でバイトストリームに保存
    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    
    # pbcopyコマンドを使用してクリップボードにコピー
    process = subprocess.Popen(
        ['osascript', '-e', 'set the clipboard to (read (POSIX file "/dev/stdin") as PNG picture)'],
        stdin=subprocess.PIPE
    )
    
    # 一時ファイルを使用する方法
    import tempfile
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
        image.save(tmp_file, format='PNG')
        tmp_path = tmp_file.name
    
    # AppleScriptを使用して画像をクリップボードにコピー
    subprocess.run([
        'osascript', '-e',
        f'set the clipboard to (read (POSIX file "{tmp_path}") as PNG picture)'
    ])
    
    # 一時ファイルを削除
    import os
    os.unlink(tmp_path)


def main():
    """メイン処理"""
    if len(sys.argv) < 2:
        print("使用方法: python3 generate_qr_to_clipboard.py <URL>", file=sys.stderr)
        sys.exit(1)
    
    url = sys.argv[1].strip()
    
    if not url:
        print("エラー: URLが空です", file=sys.stderr)
        sys.exit(1)
    
    try:
        # QRコードを生成
        qr_image = generate_qr_code(url)
        
        # クリップボードにコピー
        copy_to_clipboard(qr_image)
        
        print(f"✓ QRコードをクリップボードにコピーしました: {url}")
        
    except Exception as e:
        print(f"エラー: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
