#!/bin/bash
# Automatorのデバッグ用スクリプト
# このスクリプトをAutomatorの「シェルスクリプトを実行」アクションに入れてテストしてください

echo "=== デバッグ情報 ===" >> ~/Desktop/automator_debug.txt
echo "日時: $(date)" >> ~/Desktop/automator_debug.txt
echo "引数の数: $#" >> ~/Desktop/automator_debug.txt
echo "引数1: $1" >> ~/Desktop/automator_debug.txt
echo "引数2: $2" >> ~/Desktop/automator_debug.txt
echo "すべての引数: $@" >> ~/Desktop/automator_debug.txt
echo "" >> ~/Desktop/automator_debug.txt

# 成功メッセージを表示
echo "✓ テスト成功！デスクトップの automator_debug.txt を確認してください"
