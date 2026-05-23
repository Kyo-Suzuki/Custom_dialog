# -*- coding: utf-8 -*-
"""
PySide6用の完全無音・極上モダンライトモード独自ダイアログシステム。
標準のQMessageBoxで発生するWindowsのOSシステムビープ音を100%カットし、
アンチエイリアスの効いた美しい角丸透過ウィンドウを表示します。
他プロジェクトへの流用が容易なスタンドアロン仕様です。
"""

import sys
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QWidget,
    QGraphicsDropShadowEffect,
)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QPoint
from PySide6.QtGui import QColor


class CustomMessageBox(QDialog):
    Yes = 1
    No = 0
    Ok = 1
    Cancel = 0

    def __init__(self, parent=None, title="通知", message="", icon_type="info", show_cancel=False):
        super().__init__(parent)
        self.setModal(True)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(380, 180)
        self.setWindowOpacity(0)

        if icon_type in ["warning", "critical"]:
            bg_color = "#fff8f8"
            border_color = "#fbc2c4"
            btn_color = "#f8d7da"
            btn_border = "#f5c2c7"
            btn_text = "#842029"
            btn_hover = "#f1b0b7"
            btn_pressed = "#e89ca5"
            lbl_color = "#5c191e"
            title_color = "#c85a60"
        else:
            bg_color = "#f4f9ff"
            border_color = "#b6d4fe"
            btn_color = "#e7f1ff"
            btn_border = "#b6d4fe"
            btn_text = "#004085"
            btn_hover = "#cfe2ff"
            btn_pressed = "#bacbe6"
            lbl_color = "#082a5c"
            title_color = "#007bff"

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(15, 15, 15, 15)

        self.container = QWidget()
        self.container.setObjectName("container")

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        self.container.setGraphicsEffect(shadow)

        self.container.setStyleSheet(
            f"""
            QWidget#container {{
                background-color: {bg_color};
                border: 2px solid {border_color};
                border-radius: 12px;
            }}
            QLabel {{
                color: {lbl_color};
                font-size: 13px;
                font-family: 'Segoe UI', 'Meiryo', sans-serif;
                font-weight: bold;
            }}
            QPushButton {{
                background-color: {btn_color};
                color: {btn_text};
                border: 1px solid {btn_border};
                border-radius: 4px;
                padding: 8px 20px;
                font-size: 12px;
                font-family: 'Segoe UI', 'Meiryo', sans-serif;
                font-weight: bold;
                min-width: 90px;
            }}
            QPushButton:hover {{
                background-color: {btn_hover};
            }}
            QPushButton:pressed {{
                background-color: {btn_pressed};
            }}
            QPushButton#btn_cancel {{
                background-color: #f8f9fa;
                color: #495057;
                border: 1px solid #ced4da;
            }}
            QPushButton#btn_cancel:hover {{
                background-color: #e2e6ea;
            }}
            QPushButton#btn_cancel:pressed {{
                background-color: #dae0e5;
            }}
        """
        )

        layout = QVBoxLayout(self.container)
        layout.setContentsMargins(20, 15, 20, 20)
        layout.setSpacing(12)

        self.lbl_title = QLabel(title)
        self.lbl_title.setStyleSheet(
            f"font-size: 13px; color: {title_color}; font-weight: bold; text-transform: uppercase; border: none;"
        )
        self.lbl_title.setAlignment(Qt.AlignLeft)
        layout.addWidget(self.lbl_title)

        self.lbl_message = QLabel(message)
        self.lbl_message.setStyleSheet("border: none;")
        self.lbl_message.setWordWrap(True)
        self.lbl_message.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.lbl_message, 1)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)
        btn_layout.setAlignment(Qt.AlignCenter)

        self.btn_ok = QPushButton("OK")
        self.btn_ok.clicked.connect(self.accept)

        if icon_type == "question":
            self.btn_ok.setText("はい")

        btn_layout.addWidget(self.btn_ok)

        if show_cancel:
            cancel_text = "いいえ" if icon_type == "question" else "キャンセル"
            self.btn_cancel = QPushButton(cancel_text)
            self.btn_cancel.setObjectName("btn_cancel")
            self.btn_cancel.clicked.connect(self.reject)
            btn_layout.addWidget(self.btn_cancel)

        layout.addLayout(btn_layout)
        outer_layout.addWidget(self.container)

    def showEvent(self, event):
        super().showEvent(event)

        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(350)
        self.fade_anim.setStartValue(0)
        self.fade_anim.setEndValue(1)
        self.fade_anim.setEasingCurve(QEasingCurve.OutCubic)

        self.pos_anim = QPropertyAnimation(self, b"pos")
        self.pos_anim.setDuration(400)
        curr_pos = self.pos()
        self.pos_anim.setStartValue(QPoint(curr_pos.x(), curr_pos.y() + 15))
        self.pos_anim.setEndValue(curr_pos)
        self.pos_anim.setEasingCurve(QEasingCurve.OutCubic)

        self.fade_anim.start()
        self.pos_anim.start()

    @staticmethod
    def information(parent, title, message):
        dlg = CustomMessageBox(parent, title, message, icon_type="info")
        dlg.exec()

    @staticmethod
    def warning(parent, title, message):
        dlg = CustomMessageBox(parent, title, message, icon_type="warning")
        dlg.exec()

    @staticmethod
    def critical(parent, title, message):
        dlg = CustomMessageBox(parent, title, message, icon_type="critical")
        dlg.exec()

    @staticmethod
    def question(parent, title, message, buttons=None):
        dlg = CustomMessageBox(parent, title, message, icon_type="question", show_cancel=True)
        result = dlg.exec()
        return CustomMessageBox.Yes if result == QDialog.Accepted else CustomMessageBox.No

    @staticmethod
    def select(parent, title, message, buttons, cancel_button=None):
        dlg = CustomSelectDialog(parent, title, message, buttons, cancel_button=cancel_button)
        return dlg.exec()

    Yes = 16384
    No = 65536
    Ok = 1024
    Cancel = 4194304


class CustomSelectDialog(QDialog):
    """任意のボタンIDを返す汎用選択ダイアログ"""

    def __init__(self, parent, title, message, buttons, cancel_button=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setModal(True)
        self.setWindowOpacity(0)
        self.resize(420, 190)

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(15, 15, 15, 15)

        self.container = QFrame()
        self.container.setObjectName("container")

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        self.container.setGraphicsEffect(shadow)
        self.container.setStyleSheet(
            """
            #container {
                background-color: #f4f9ff;
                border: 2px solid #b6d4fe;
                border-radius: 12px;
            }
            QLabel {
                color: #082a5c;
                font-family: 'Segoe UI', 'Meiryo', sans-serif;
                font-size: 14px;
                border: none;
                font-weight: bold;
            }
            QPushButton {
                background-color: #e7f1ff;
                color: #004085;
                border: 1px solid #b6d4fe;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 13px;
                font-weight: bold;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #cfe2ff;
                border-color: #888888;
            }
            QPushButton:pressed {
                background-color: #bacbe6;
            }
            QPushButton#btn_cancel {
                background-color: #f8f9fa;
                border: 1px solid #ced4da;
                color: #495057;
            }
            QPushButton#btn_cancel:hover {
                background-color: #e2e6ea;
            }
        """
        )

        layout = QVBoxLayout(self.container)
        layout.setContentsMargins(25, 20, 25, 25)
        layout.setSpacing(15)

        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font-size: 13px; color: #007bff; font-weight: bold; text-transform: uppercase;")
        layout.addWidget(lbl_title)

        lbl_message = QLabel(message)
        lbl_message.setWordWrap(True)
        lbl_message.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl_message)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)
        btn_layout.setAlignment(Qt.AlignCenter)

        for button_id, label in buttons:
            button = QPushButton(label)
            button.clicked.connect(lambda _checked=False, value=button_id: self.done(value))
            btn_layout.addWidget(button)

        if cancel_button is not None:
            cancel_id, cancel_label = cancel_button
            self.btn_cancel = QPushButton(cancel_label)
            self.btn_cancel.setObjectName("btn_cancel")
            self.btn_cancel.clicked.connect(lambda _checked=False, value=cancel_id: self.done(value))
            btn_layout.addWidget(self.btn_cancel)

        layout.addLayout(btn_layout)
        outer_layout.addWidget(self.container)

    def showEvent(self, event):
        super().showEvent(event)

        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(350)
        self.fade_anim.setStartValue(0)
        self.fade_anim.setEndValue(1)
        self.fade_anim.setEasingCurve(QEasingCurve.OutCubic)

        self.pos_anim = QPropertyAnimation(self, b"pos")
        self.pos_anim.setDuration(400)
        curr_pos = self.pos()
        self.pos_anim.setStartValue(QPoint(curr_pos.x(), curr_pos.y() + 15))
        self.pos_anim.setEndValue(curr_pos)
        self.pos_anim.setEasingCurve(QEasingCurve.OutCubic)

        self.fade_anim.start()
        self.pos_anim.start()


QMessageBox = CustomMessageBox

# --- 単体での起動テスト用デモブロック ---
if __name__ == "__main__":
    app = QApplication(sys.argv)

    QMessageBox.information(None, "通知", "情報ダイアログの表示テストです")

    ans = QMessageBox.question(None, "確認", "続行しますか")
    if ans == QMessageBox.Yes:
        selected = QMessageBox.select(
            None,
            "選択",
            "処理内容を選んでください",
            buttons=[
                (10, "実行"),
                (20, "確認のみ"),
            ],
            cancel_button=(0, "キャンセル"),
        )
        QMessageBox.information(None, "結果", f"戻り値: {selected}")
    else:
        QMessageBox.critical(None, "終了", "処理を中止しました")
