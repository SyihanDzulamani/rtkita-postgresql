from PyQt5.QtWidgets import QFrame, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt

class Sidebar(QFrame):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.setFixedWidth(200)

        self.setStyleSheet("""
            QFrame {
                background-color: #2F80ED;
            }
            QLabel {
                color: white;
                font-weight: bold;
                font-size: 20px;
                margin: 8px;
            }
            QPushButton {
                background-color: transparent;
                color: white;
                padding: 10px;
                text-align: left;
                border: none;
            }
            QPushButton:hover {
                background-color: #1A5FB3;
                border-radius: 5px;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)

        title = QLabel("RT-Kita")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Tombol yang disimpan sebagai atribut
        self.btn_home = QPushButton("Dashboard")
        self.btn_warga = QPushButton("Warga Kita")
        self.btn_kas = QPushButton("Kas Kita")
        self.btn_notulensi = QPushButton("Notulensi")

        buttons = [self.btn_home, self.btn_warga, self.btn_kas, self.btn_notulensi]
        for i, btn in enumerate(buttons):
            btn.clicked.connect(lambda _, idx=i: self.stacked_widget.setCurrentIndex(idx))
            layout.addWidget(btn)

        layout.addStretch()
        self.setLayout(layout)
