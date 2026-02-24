# Mac用 QRコード生成コンテキストメニュー

Mac上でURLを選択して右クリックメニューからQRコードを生成し、クリップボードにコピーするツールです。

## セットアップ手順

### 1. 自動セットアップ（推奨）

インストールスクリプトを実行するだけで完了します：

```bash
cd "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成"
./install.sh
```

このスクリプトは以下を自動的に行います：
- Python仮想環境（venv）の作成
- 必要なライブラリのインストール
- 実行権限の付与

### 2. Automator Quick Actionの作成

1. **Automator**を起動（Spotlight検索で"Automator"と入力）

2. **"新規書類"**を選択 → **"クイックアクション"**を選択

3. 右上の設定：
   - **"ワークフローが受け取る現在の項目："** → **"テキスト"**
   - **"検索対象："** → **"任意のアプリケーション"**

4. 左側のアクションリストから以下を追加：
   - **"シェルスクリプトを実行"**をダブルクリック

5. シェルスクリプトの設定：
   - **"シェル："** → **/bin/zsh**
   - **"入力の引き渡し方法："** → **"引数として"**
   - スクリプト内容：
   ```bash
   "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/venv/bin/python3" "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/generate_qr_to_clipboard.py" "$1"
   ```
   
   注: 仮想環境内のpython3を使用しています

6. **ファイル** → **保存** → 名前を **"URLからQRコード生成"** として保存

### 4. 使い方

1. 任意のアプリケーション（ブラウザ、メモ帳など）でURLを選択
2. 右クリック（または2本指タップ）
3. **"サービス"** または **"クイックアクション"** → **"URLからQRコード生成"**を選択
4. QRコードが自動的にクリップボードにコピーされます
5. 画像編集アプリやメッセージアプリで**⌘+V**で貼り付け可能

## 動作確認

コマンドラインで動作確認：

```bash
cd "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成"
./venv/bin/python3 generate_qr_to_clipboard.py "https://www.google.com"
```

成功すると、QRコードがクリップボードにコピーされ、任意の場所に貼り付けできます。

## トラブルシューティング

### ⚠️ エラー: "attempt to insert nil object from objects[0]"

このエラーは、Automatorで**テキストが正しく渡されていない**ことが原因です。

**必ずチェックすべきポイント（重要！）：**

1. **Automatorウィンドウの最上部の設定**：
   ```
   ワークフローが受け取る現在の項目: テキスト
   検索対象: 任意のアプリケーション
   ```
   ※この設定がないと、選択したテキストがシェルスクリプトに渡されません！

2. **「シェルスクリプトを実行」アクションの設定**：
   ```
   シェル: /bin/zsh
   入力の引き渡し方法: 引数として
   ```

3. **スクリプトは正確にこう書く**（パスにスペースがあるので注意！）：
   ```bash
   "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/venv/bin/python3" "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/generate_qr_to_clipboard.py" "$1"
   ```
   ※パス全体を `"` で囲むのを忘れずに！

4. **テスト方法**：
   - Automator内で、右上の「実行」ボタンを押す
   - 「このワークフローをテストします」というダイアログが出たら、テキスト欄に `https://www.google.com` と入力
   - 実行してエラーが出ないか確認

5. **それでもエラーが出る場合**：
   
   **デバッグスクリプトを使用：**
   
   Automatorの「シェルスクリプトを実行」アクションに、以下のスクリプトを入れてテストしてください：
   ```bash
   "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/test_automator_debug.sh"
   ```
   
   実行後、デスクトップに `automator_debug.txt` というファイルが作成されます。
   このファイルを開いて、引数が正しく渡されているか確認してください。
   
   **または、以下のシンプルなスクリプトでテスト：**
   ```bash
   echo "受け取ったテキスト: $1"
   ```
   これで「受け取ったテキスト: (選択したURL)」と表示されれば、Automatorの設定は正しいです。

### Automatorでエラーが出る場合

1. **仮想環境のpython3パスを確認**：
   ```bash
   ls -la "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/venv/bin/python3"
   ```

2. **スクリプトのパスを確認**：
   ```bash
   ls -la "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成/generate_qr_to_clipboard.py"
   ```

3. **手動でテスト**：
   ```bash
   cd "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成"
   ./venv/bin/python3 generate_qr_to_clipboard.py "https://example.com"
   ```

### ライブラリがインストールされているか確認

```bash
cd "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成"
./venv/bin/python3 -c "import qrcode; print('OK')"
./venv/bin/python3 -c "import PIL; print('OK')"
```

### 仮想環境を再作成する場合

```bash
cd "/Users/Yukis_MacBook/Documents/Cursor/QRコード作成"
rm -rf venv
./install.sh
```

## 代替案

### オプション1: Homebrewのqrencodeを使用

```bash
brew install qrencode
```

シンプルなシェルスクリプト版も作成できます。

### オプション2: AppleScriptのみで実装

必要に応じてより軽量な実装も可能です。

## カスタマイズ

`generate_qr_to_clipboard.py`の以下のパラメータを変更できます：

- `box_size`: QRコードのサイズ（デフォルト: 10）
- `border`: 余白のサイズ（デフォルト: 4）
- `error_correction`: エラー訂正レベル（L, M, Q, H）
