from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt5.QtCore import Qt
from controllers.kas_controller import KasController
from datetime import datetime


class FormPemasukanLain(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tambah Pemasukan Lain")
        self.setFixedSize(300, 200)
        self.controller = KasController()

        layout = QVBoxLayout()

        self.keterangan_input = QLineEdit()
        self.keterangan_input.setPlaceholderText("Masukkan keterangan")
        layout.addWidget(QLabel("Keterangan:"))
        layout.addWidget(self.keterangan_input)

        self.jumlah_input = QLineEdit()
        self.jumlah_input.setPlaceholderText("Masukkan nominal pemasukkan (Rp)")
        layout.addWidget(QLabel("Nominal Pemasukkan:"))
        layout.addWidget(self.jumlah_input)

        simpan_btn = QPushButton("Simpan")
        simpan_btn.clicked.connect(self.simpan_data)
        layout.addWidget(simpan_btn)

        self.setLayout(layout)

    def simpan_data(self):
        keterangan = self.keterangan_input.text()
        jumlah = self.jumlah_input.text()

        if not keterangan or not jumlah:
            QMessageBox.warning(self, "Peringatan", "Semua field wajib diisi.")
            return

        try:
            jumlah = int(jumlah)
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah harus berupa angka.")
            return

        now = datetime.now()
        tanggal = now.strftime("%Y-%m-%d")
        tahun = now.year
        bulan = now.month

        self.controller.tambah_pemasukan_lain(tanggal, keterangan, jumlah, tahun, bulan)
        QMessageBox.information(self, "Sukses", "Data berhasil disimpan.")
        self.accept()
