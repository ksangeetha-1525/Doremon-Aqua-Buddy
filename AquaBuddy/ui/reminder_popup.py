from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton
)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QGuiApplication


class ReminderPopup(QWidget):

    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):

        # -----------------------------
        # Window Size
        # -----------------------------
        self.setFixedSize(320, 170)

        # -----------------------------
        # Window Style
        # -----------------------------
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )

        self.setStyleSheet("""
            QWidget{
                background:white;
                border:2px solid #87CEFA;
                border-radius:18px;
            }

            QPushButton{
                background:#EAF6FF;
                border:1px solid #87CEFA;
                border-radius:10px;
                font-size:12px;
                padding:8px;
            }

            QPushButton:hover{
                background:#D5EEFF;
            }
        """)

        # -----------------------------
        # Title
        # -----------------------------
        title = QLabel("💧 Time to Drink Water!", self)
        title.move(20, 15)
        title.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))

        # -----------------------------
        # Subtitle
        # -----------------------------
        subtitle = QLabel("Stay hydrated and healthy 💙", self)
        subtitle.move(20, 50)
        subtitle.setFont(QFont("Segoe UI", 10))

        # -----------------------------
        # Snooze Button
        # -----------------------------
        self.snoozeBtn = QPushButton("😴 Snooze", self)
        self.snoozeBtn.setGeometry(20, 100, 120, 45)

        # -----------------------------
        # I Drank Button
        # -----------------------------
        self.drankBtn = QPushButton("✅ I Drank", self)
        self.drankBtn.setGeometry(170, 100, 120, 45)

        # -----------------------------
        # Position Popup Below Character
        # -----------------------------
        screen = QGuiApplication.primaryScreen()
        geometry = screen.availableGeometry()

        # Same X position as character
        x = (geometry.width() - self.width()) // 2

        # Popup below the character
        y = (geometry.height() - self.height()) // 2 + 240

        self.move(x, y)