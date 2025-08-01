# ui/notulensi/detail_notulensi.py

from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QFrame, QTextEdit,
    QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QIcon, QColor, QFont
from PyQt5.QtCore import Qt, QSize


class DetailNotulensi(QWidget):
    def __init__(self, stacked_widget, data, halaman_notulensi):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.data = data
        self.halaman_notulensi = halaman_notulensi

        # ===== LAYOUT UTAMA =====
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(20)

        # ===== HEADER =====
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
                border-bottom: 0px solid rgba(0, 0, 0, 0.1);
            }
        """)

        back_btn = QPushButton()
        back_btn.setIcon(QIcon("assets/back.png"))  # Ganti dengan path ikon kamu
        back_btn.setIconSize(QSize(29, 29))         # Ukuran ikon
        back_btn.setFixedSize(36, 36)               # Ukuran tombol
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: #ecf0f1;
                border-radius: 18px;
            }
        """)

        back_btn.clicked.connect(self.kembali)

        title = QLabel("Notulensi")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(10, 0, 10, 0)
        header_layout.addWidget(back_btn)
        header_layout.addWidget(title)
        header_layout.addStretch()
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        main_layout.addWidget(header)

        # ===== CONTAINER DETAIL =====
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 10px;
                margin: 10px;
            }
        """)
        container_layout = QVBoxLayout()
        container_layout.setSpacing(10)

        # === Judul dan Tanggal ===
        top_layout = QHBoxLayout()
        judul_label = QLabel(self.data["judul"])
        judul_label.setFont(QFont("Arial", 16, QFont.Bold))
        judul_label.setStyleSheet("color: #2c3e50;")

        tanggal_label = QLabel(self.data["tanggal"])
        tanggal_label.setStyleSheet("""
            background-color: #ffffff;
            padding: 6px 12px;
            border: 1px solid #7A7A7A;
            border-radius: 10px;
            color: #2c3e50;
        """)

        top_layout.addWidget(judul_label)
        top_layout.addStretch()
        top_layout.addWidget(tanggal_label)

        # === Isi Notulensi ===
        isi_text = QTextEdit()
        isi_text.setReadOnly(True)
        isi_text.setText(self.data["isi"])
        isi_text.setStyleSheet("""
            QTextEdit {
                background-color: transparent;
                border: none;
                color: #2c3e50;
            }
        """)

        container_layout.addLayout(top_layout)
        container_layout.addWidget(isi_text)
        container.setLayout(container_layout)

        main_layout.addWidget(container)
        self.setLayout(main_layout)

    def kembali(self):
        self.stacked_widget.setCurrentWidget(self.halaman_notulensi)  # atau setCurrentWidget ke NotulensiPage
