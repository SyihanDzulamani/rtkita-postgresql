from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from datetime import datetime
from database.db_connection import get_connection

class FormPengeluaran(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tambah Pengeluaran")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout()
        self.keterangan_input = QLineEdit()
        self.keterangan_input.setPlaceholderText("Keterangan")

        self.jumlah_input = QLineEdit()
        self.jumlah_input.setPlaceholderText("Masukkan nominal pengeluaran")
        self.jumlah_input.setValidator(parent.controller.get_only_int_validator())

        simpan_btn = QPushButton("Simpan")
        simpan_btn.clicked.connect(self.simpan_pengeluaran)

        layout.addWidget(QLabel("Keterangan:"))
        layout.addWidget(self.keterangan_input)
        layout.addWidget(QLabel("Nominal Pengeluaran:"))
        layout.addWidget(self.jumlah_input)
        layout.addWidget(simpan_btn)

        self.setLayout(layout)

    def simpan_pengeluaran(self):
        keterangan = self.keterangan_input.text()
        jumlah = self.jumlah_input.text()

        if not keterangan or not jumlah:
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi.")
            return

        tanggal = datetime.now().strftime("%Y-%m-%d")
        bulan = datetime.now().month
        tahun = datetime.now().year

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pengeluaran (tanggal, keterangan, jumlah, tahun, bulan)
            VALUES (?, ?, ?, ?, ?)
        """, (tanggal, keterangan, int(jumlah), tahun, bulan))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Sukses", "Pengeluaran berhasil ditambahkan.")
        self.accept()
