# -*- coding: utf-8 -*-
"""
custom_dialog.py の動作を確認するためのテスト用スクリプト。
各ダイアログの表示と戻り値の動作を検証します。
"""

import sys
from PySide6.QtWidgets import QApplication
from custom_dialog import QMessageBox

def run_test():
    app = QApplication(sys.argv)

    print("1. 情報ダイアログを表示します...")
    QMessageBox.information(None, "テスト: 情報", "これは情報通知のテストです。")

    print("2. 警告ダイアログを表示します...")
    QMessageBox.warning(None, "テスト: 警告", "これは警告ダイアログのテストです。背景が赤くなります。")

    print("3. エラーダイアログを表示します...")
    QMessageBox.critical(None, "テスト: エラー", "これはエラーダイアログのテストです。")

    print("4. 確認ダイアログを表示します...")
    ans = QMessageBox.question(None, "テスト: 確認", "「はい」か「いいえ」を選択してください。")
    if ans == QMessageBox.Yes:
        print(" -> 「はい」が選択されました。")
    else:
        print(" -> 「いいえ」または閉じられました。")

    print("5. 汎用選択ダイアログを表示します...")
    buttons = [
        (100, "オプションA"),
        (200, "オプションB"),
        (300, "オプションC")
    ]
    result = QMessageBox.select(
        None,
        "テスト: 汎用選択",
        "いずれかのボタンをクリックしてください。",
        buttons=buttons,
        cancel_button=(0, "キャンセル")
    )
    
    if result == 100:
        print(" -> オプションA (100) が選択されました。")
    elif result == 200:
        print(" -> オプションB (200) が選択されました。")
    elif result == 300:
        print(" -> オプションC (300) が選択されました。")
    else:
        print(f" -> キャンセルまたは閉じるが押されました (戻り値: {result})")

    print("\nすべてのテスト表示が終了しました。")
    # sys.exit(0) # GUIをループさせたい場合は app.exec() が必要ですが、順次表示のため省略

if __name__ == "__main__":
    run_test()
