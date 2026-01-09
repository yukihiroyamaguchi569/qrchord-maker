#!/bin/bash
# QRコード生成ツールのインストールスクリプト

# スクリプトのディレクトリを取得
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "📦 QRコード生成ツールをセットアップしています..."

# Python3の確認
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3がインストールされていません"
    echo "Homebrewでインストールしてください: brew install python3"
    exit 1
fi

echo "✓ Python3を検出: $(which python3)"

# 仮想環境を作成
echo "🔧 仮想環境を作成しています..."
if [ -d "venv" ]; then
    echo "⚠️  既存のvenvディレクトリを削除します..."
    rm -rf venv
fi

python3 -m venv venv

# 仮想環境をアクティベート
echo "📥 仮想環境で必要なライブラリをインストールしています..."
source venv/bin/activate

# 必要なPythonパッケージをインストール
pip install --upgrade pip
pip install qrcode[pil] pillow

# スクリプトに実行権限を付与
chmod +x generate_qr_to_clipboard.py

echo ""
echo "✅ セットアップ完了!"
echo ""
echo "📁 作成されたもの:"
echo "  - venv/ (仮想環境)"
echo ""
echo "次のステップ:"
echo "1. Automatorを開く"
echo "2. 新規書類 → クイックアクション を選択"
echo "3. README.mdの手順に従ってQuick Actionを作成"
echo ""
echo "💡 重要: Automatorのスクリプトでは venv/bin/python3 を使用してください"
echo ""
echo "動作テスト:"
echo "  ./venv/bin/python3 generate_qr_to_clipboard.py 'https://www.google.com'"
