from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QSizePolicy, QSpacerItem,
    QFrame, QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QColor, QIcon
from PyQt5.QtCore import Qt,QSize
from controllers.kas_controller import KasController  # asumsi controller sudah ada

class RiwayatTransaksiPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.table = None

        # Inisialisasi layout utama
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(0, 0, 0, 0)  # opsional: beri margin dalam
        self.layout.setSpacing(15)  # opsional: beri spasi antar widget
        self.setLayout(self.layout)

        # Bangun header dan konten
        self.header_lay()
        self.konten_lay()

    def header_lay(self):
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
                border-bottom: 0px solid rgba(0, 0, 0, 0.1);
            }
        """)

        # Tombol kembali
        back_btn = QPushButton()
        back_btn.setIcon(QIcon("assets/back.png"))  # Pastikan file ada
        back_btn.setIconSize(QSize(29, 29))
        back_btn.setFixedSize(36, 36)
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
        back_btn.clicked.connect(self.kembali_ke_kas)

        # Judul halaman
        title = QLabel("Riwayat Transaksi")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        # Layout header
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(10)
        header_layout.addWidget(back_btn)
        header_layout.addWidget(title)
        header_layout.addStretch()
        header.setLayout(header_layout)

        # Efek bayangan bawah header
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        # Tambahkan ke layout utama
        self.layout.addWidget(header)


    def konten_lay(self):
        # ========= Bungkus 1: Kontainer luar untuk tombol + isi =========
        kontainer_luar = QFrame()
        kontainer_luar.setStyleSheet("""
            QFrame {
                background-color: transparent;
                border-radius: 16px;
            }
        """)
        kontainer_luar.setContentsMargins(0, 0, 0, 0)

        layout_luar = QVBoxLayout(kontainer_luar)
        layout_luar.setSpacing(20)
        layout_luar.setContentsMargins(10, 10, 10, 10)

        # ========= Filter Button Layout =========
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)

        self.kas_btn = QPushButton("Riwayat Kas")
        self.pemasukan_btn = QPushButton("Riwayat Pemasukan")
        self.pengeluaran_btn = QPushButton("Riwayat Pengeluaran")

        for btn in (self.kas_btn, self.pemasukan_btn, self.pengeluaran_btn):
            btn.setCheckable(True)
            btn.setFixedSize(200, 40)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #ecf0f1;
                    border: 1px solid #bdc3c7;
                    border-radius: 10px;
                }
                QPushButton:checked {
                    background-color: #3498db;
                    color: white;
                    border: 2px solid #2980b9;
                }
            """)
            filter_layout.addWidget(btn)

        self.kas_btn.clicked.connect(self.tampilkan_riwayat_kas)
        self.pemasukan_btn.clicked.connect(self.tampilkan_riwayat_pemasukan)
        self.pengeluaran_btn.clicked.connect(self.tampilkan_riwayat_pengeluaran)

        layout_luar.addLayout(filter_layout)

        # ========= Bungkus 2: Kontainer untuk tabel =========
        self.tabel_frame = QFrame()
        self.tabel_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 14px;
            }
        """)
        self.tabel_frame.setContentsMargins(10, 10, 10, 10)

        self.tabel_layout = QVBoxLayout(self.tabel_frame)
        self.tabel_layout.setContentsMargins(10, 10, 10, 10)
        layout_luar.addWidget(self.tabel_frame)

        # ========= Tambahkan ke layout utama =========
        self.layout.addWidget(kontainer_luar)

        # ========= Tampilkan data default =========
        self.tampilkan_riwayat_kas()
        
    def tampilkan_riwayat_kas(self):
        self.set_active_button(self.kas_btn)
        data = KasController.get_riwayat_kas()

        # Hapus tabel lama dari layout (kalau ada)
        if self.table:
            self.tabel_layout.removeWidget(self.table)
            self.table.deleteLater()
            self.table = None


        # Buat tabel baru
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Nama", "Keterangan", "Jumlah", "Tahun", "Bulan"])
        self.table.setColumnWidth(0, 120)
        self.table.setColumnWidth(1, 350)
        self.table.setColumnWidth(2, 140)
        self.table.setColumnWidth(3, 100)
        self.table.setColumnWidth(4, 100)
        self.table.setColumnWidth(5, 100)

        self.tabel_layout.addWidget(self.table)
        self.isi_tabel(data)


    def tampilkan_riwayat_pemasukan(self):
        self.set_active_button(self.pemasukan_btn)
        data = KasController.get_riwayat_pemasukan_lain()

        if self.table:
            self.tabel_layout.removeWidget(self.table)
            self.table.deleteLater()
            self.table = None

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Keterangan", "Jumlah"])
        self.table.setColumnWidth(0, 150)
        self.table.setColumnWidth(1, 350)
        self.table.setColumnWidth(2, 120)

        self.tabel_layout.addWidget(self.table)
        self.isi_tabel(data)


    def tampilkan_riwayat_pengeluaran(self):
        self.set_active_button(self.pengeluaran_btn)
        data = KasController.get_riwayat_pengeluaran()

        if self.table:
            self.tabel_layout.removeWidget(self.table)
            self.table.deleteLater()
            self.table = None

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Keterangan", "Jumlah"])
        self.table.setColumnWidth(0, 150)
        self.table.setColumnWidth(1, 350)
        self.table.setColumnWidth(2, 120)


        self.tabel_layout.addWidget(self.table)
        self.isi_tabel(data)




    def isi_tabel(self, data):
        self.table.setRowCount(0)
        for row_idx, row in enumerate(data):
            self.table.insertRow(row_idx)
            for col_idx, item in enumerate(row):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(item)))

    def set_active_button(self, active_btn):
        for btn in (self.kas_btn, self.pemasukan_btn, self.pengeluaran_btn):
            btn.setChecked(btn == active_btn)

    def kembali_ke_kas(self):
        self.stacked_widget.setCurrentIndex(2)