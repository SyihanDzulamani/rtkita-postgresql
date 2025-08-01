from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout, QFrame,
    QGraphicsDropShadowEffect, QMessageBox, QSizePolicy
)
from PyQt5.QtGui import QIcon, QColor
from PyQt5.QtCore import Qt, QSize
from ui.notulensi.form_notulensi import FormNotulensi
from controllers.notulensi_controller import get_all_notulensi


class NotulensiPage(QWidget):
    def __init__(self, stacked_widget, data=None, callback=None):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.is_edit = data is not None
        self.data_lama = data
        self.callback = callback

        # Layout utama
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(15)

        # ===== HEADER =====
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
                border-bottom: 0px solid rgba(0, 0, 0, 0.1);
            }
        """)

        header_layout = QVBoxLayout()
        title = QLabel("Notulensi")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        header_layout.addWidget(title)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        main_layout.addWidget(header)

        # ===== DAFTAR CARD NOTULENSI =====
        self.card_container = QVBoxLayout()
        main_layout.addLayout(self.card_container)

        # Tambahkan dummy card notulensi
        self.load_notulensi()


        # Spacer supaya tombol plus di bawah
        main_layout.addStretch()

        # ===== TOMBOL PLUS (kiri bawah) =====
        tombol_layout = QHBoxLayout()
        tombol_layout.setContentsMargins(10, 10, 10, 10)

        tambah_btn = QPushButton()
        tambah_btn.setIcon(QIcon("assets/plus.png"))
        tambah_btn.setIconSize(QSize(40, 40))
        tambah_btn.setFixedSize(40, 40)
        tambah_btn.setStyleSheet("""
            border: none;
        """)
        tambah_btn.clicked.connect(self.buka_form_notulensi)

        tombol_layout.addWidget(tambah_btn, alignment=Qt.AlignLeft)
        main_layout.addLayout(tombol_layout)

        self.setLayout(main_layout)

    # ===== Fungsi tampilkan satu card notulensi =====
    def tampilkan_card_notulensi(self, data):
        class ClickableCard(QFrame):
            def __init__(self, parent=None, data=None, stacked_widget=None, notulensi_page=None):
                super().__init__(parent)
                self.data = data
                self.stacked_widget = stacked_widget
                self.notulensi_page = notulensi_page

            def mousePressEvent(self, event):
                if event.button() == Qt.LeftButton:
                    from ui.notulensi.detail_notulensi import DetailNotulensi
                    detail_page = DetailNotulensi(self.stacked_widget, self.data, self.notulensi_page)
                    self.stacked_widget.addWidget(detail_page)
                    self.stacked_widget.setCurrentWidget(detail_page)


        # Inisialisasi card sebagai ClickableCard
        card = ClickableCard(self, data, self.stacked_widget, self)
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 10px;
                margin-left : 10px;
                margin-right : 10px;
            }
        """)
        card.setFrameShape(QFrame.StyledPanel)

        card_layout = QHBoxLayout()
        card_layout.setContentsMargins(10, 5, 10, 5)

        # === Info Judul & Tanggal ===
        info_layout = QVBoxLayout()
        judul_label = QLabel(data["judul"])
        judul_label.setStyleSheet("font-weight: bold; font-size: 16px; color: #2c3e50;")

        tanggal_label = QLabel(data["tanggal"])
        tanggal_label.setStyleSheet("font-size: 12px; color: gray;")

        info_layout.addWidget(judul_label)
        info_layout.addWidget(tanggal_label)

        # === Tombol edit & hapus ===
        btn_layout = QVBoxLayout()
        btn_layout.setAlignment(Qt.AlignRight)

        edit_btn = QPushButton()
        edit_btn.setIcon(QIcon("assets/edit.png"))
        edit_btn.setIconSize(QSize(24, 24))
        edit_btn.setFixedSize(40, 40)
        edit_btn.setStyleSheet("""
            border-radius: 5px;
            padding: 5px;
            width: 18px;
            height: 18px;
        """)

        hapus_btn = QPushButton()
        hapus_btn.setIcon(QIcon("assets/hapus.png"))
        hapus_btn.setIconSize(QSize(24, 24))
        hapus_btn.setFixedSize(40, 40)
        hapus_btn.setStyleSheet("""
            border-radius: 5px;
            padding: 5px;
            width: 18px;
            height: 18px;
        """)

        edit_btn.clicked.connect(lambda _, data=data: self.edit_notulensi(data))
        hapus_btn.clicked.connect(lambda _, id=data["id"]: self.hapus_notulensi(id))

        btn_layout.addWidget(edit_btn)
        btn_layout.addWidget(hapus_btn)

        card_layout.addLayout(info_layout)
        card_layout.addStretch()
        card_layout.addLayout(btn_layout)

        card.setLayout(card_layout)
        self.card_container.addWidget(card)


    def load_notulensi(self):
        # Bersihkan card lama
        while self.card_container.count():
            item = self.card_container.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        # Ambil data dari database
        notulensi_list = get_all_notulensi()
        for item in notulensi_list:
            data = {
                "id": item[0],
                "tanggal": item[1],
                "judul": item[2],
                "isi": item[3]
            }
            self.tampilkan_card_notulensi(data)

    # ===== Aksi tombol tambah =====
    def buka_form_notulensi(self):
        form = FormNotulensi(self.stacked_widget)
        self.stacked_widget.addWidget(form)
        self.stacked_widget.setCurrentWidget(form)

    def edit_notulensi(self, data):
        from ui.notulensi.form_notulensi import FormNotulensi

        form = FormNotulensi(
            self.stacked_widget,
            data=data,
            callback=self.load_notulensi
        )
        self.stacked_widget.addWidget(form)
        self.stacked_widget.setCurrentWidget(form)


    def hapus_notulensi(self, id):
        confirm = QMessageBox.question(self, "Konfirmasi", "Yakin ingin menghapus notulensi ini?",
                                        QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            from controllers.notulensi_controller import hapus_notulensi
            hapus_notulensi(id)
            self.load_notulensi()  # refresh daftar card
