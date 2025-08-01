from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QFrame
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor

class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()


        # HEADER
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
                border-bottom: 0px solid rgba(0, 0, 0, 0.1);
                
            }
        """)
        header_layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        title = QLabel("Dashboard")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        header_layout.addWidget(title)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0,0,0,50))
        shadow.setOffset(0, 2)

        header.setGraphicsEffect(shadow)

        # ISI KONTEN
        

        layout.addWidget(header)
        layout.addStretch()

        self.setLayout(layout)
