from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QGraphicsDropShadowEffect,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem, QLineEdit,
    QMessageBox, QDialog, QFileDialog
)

from datetime import datetime
from PyQt5.QtGui import QColor, QIcon
from PyQt5.QtCore import Qt, QSize
from ui.warga_kita.form_warga import FormPageWarga
from controllers.warga_controller import get_semua_warga
from controllers.warga_controller import hapus_warga
from ui.warga_kita.export import ExportPopup
from controllers.export_controller import ambil_data_terfilter,export_ke_pdf

class WargaPage(QWidget):
    def __init__(self, stacked_widget=None):
        super().__init__()
        self.stacked_widget = stacked_widget

        # Layout utama
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(self.layout)

        self.header_lay()
        self.konten_lay()

        # ===== HEADER =====
    def header_lay(self):
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
                border-bottom: 0px solid rgba(0, 0, 0, 0.1);
            }
        """)
        header_layout = QHBoxLayout()
        title = QLabel("Warga Kita")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Cari Nama, NIK atau NKK...")
        self.search_input.setFixedHeight(40)
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 5px 10px;
                border-radius: 20px;
                border: 1px solid #ccc;
            }
        """)        
        self.search_input.textChanged.connect(self.handle_search)

        export_btn = QPushButton("Export")
        export_btn.setFixedHeight(36)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 5px 15px;
                border-radius: 18px;
            }
            QPushButton:hover {
                background-color: #76B0FF;
            }
        """)
        export_btn.clicked.connect(self.buka_export_popup)

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.search_input)
        header_layout.addWidget(export_btn)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        self.layout.addWidget(header)

    def konten_lay(self):
        # ===== WRAPPER LUAR =====
        outer_wrapper = QWidget()
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(10, 10, 10, 10)
        outer_wrapper.setLayout(outer_layout)

        # ===== WRAPPER DALAM UNTUK TABEL (ADA BORDER RADIUS) =====
        konten_wrapper = QWidget()
        konten_layout = QVBoxLayout()
        konten_layout.setContentsMargins(15, 15, 15, 15)
        konten_wrapper.setLayout(konten_layout)

        konten_wrapper.setStyleSheet("""
            background-color: #ffffff;
            border: 0 px solid #ccc;
            border-radius: 12px;
        """)

        # ===== TABEL DATA WARGA =====
        self.table = QTableWidget()
        self.table.setColumnCount(20)
        self.table.setHorizontalHeaderLabels([
            "Edit", "Hapus", "Nama", "NIK", "NKK", "Jenis Kelamin", "Tanggal Lahir",
            "Agama", "Pendidikan", "Jenis Pekerjaan", "Status Perkawinan",
            "Status Hubungan dalam Keluarga", "Nama Ayah", "Nama Ibu",
            "Golongan Darah", "No HP", "PKH", "KIP", "KIS", "Status Hidup"
        ])
        konten_layout.addWidget(self.table, stretch=1)

        self.load_data_ke_tabel()

        # ===== MASUKKAN WRAPPER DALAM KE OUTER =====
        outer_layout.addWidget(konten_wrapper)

        # ===== TOMBOL TAMBAH WARGA DI BAWAH TABEL (TAPI DI LUAR WRAPPER TABEL) =====
        bottom_button_layout = QHBoxLayout()
        bottom_button_layout.setContentsMargins(0, 10, 0, 0)
        bottom_button_layout.addWidget(self.make_add_button())
        bottom_button_layout.addStretch()
        outer_layout.addLayout(bottom_button_layout)

        # ===== MASUKKAN WRAPPER LUAR KE LAYOUT UTAMA =====
        self.layout.addWidget(outer_wrapper)




    def load_data_ke_tabel(self):
        data_warga = get_semua_warga()
        self.table.setRowCount(len(data_warga))

        for row, warga in enumerate(data_warga):
            nama = warga[1]
            nik = warga[2]
            nkk = warga[3]
            jk = warga[4]
            ttl = f"{warga[5]}, {warga[6]}"
            agama = warga[7]
            pendidikan = warga[8]
            jenisPekerjaan = warga[9]
            statusPerkawinan = warga[10]
            statusHubungan = warga[11]
            namaAyah = warga[12]
            namaIbu = warga[13]
            golonganDarah = warga[15]
            noHp = warga[14]
            pkh = warga[16]
            kip = warga[17]
            kis = warga[18]
            statusHidup = warga[19]
             

            self.table.setItem(row, 2, QTableWidgetItem(nama))
            self.table.setItem(row, 3, QTableWidgetItem(nik))
            self.table.setItem(row, 4, QTableWidgetItem(nkk))
            self.table.setItem(row, 5, QTableWidgetItem(jk))
            self.table.setItem(row, 6, QTableWidgetItem(ttl))
            self.table.setItem(row, 7, QTableWidgetItem(agama))
            self.table.setItem(row, 8, QTableWidgetItem(pendidikan))
            self.table.setItem(row, 9, QTableWidgetItem(jenisPekerjaan))
            self.table.setItem(row, 10, QTableWidgetItem(statusPerkawinan))
            self.table.setItem(row, 11, QTableWidgetItem(statusHubungan))
            self.table.setItem(row, 12, QTableWidgetItem(namaAyah))
            self.table.setItem(row, 13, QTableWidgetItem(namaIbu))
            self.table.setItem(row, 14, QTableWidgetItem(golonganDarah))
            self.table.setItem(row, 15, QTableWidgetItem(noHp))
            self.table.setItem(row, 16, QTableWidgetItem(pkh))
            self.table.setItem(row, 17, QTableWidgetItem(kip))
            self.table.setItem(row, 18, QTableWidgetItem(kis))
            self.table.setItem(row, 19, QTableWidgetItem(statusHidup))
            
            self.table.resizeColumnsToContents()

             # Tombol Edit
            edit_btn = QPushButton()
            edit_btn.setIcon(QIcon("assets/edit.png"))  # Ganti dengan path ikon edit
            edit_btn.setStyleSheet("""
                border-radius: 5px;
                padding: 5px;
            """)
            edit_btn.clicked.connect(lambda _, data=warga: self.edit_data_warga(data))
            self.table.setCellWidget(row, 0, edit_btn)
            # Tombol Hapus
            hapus_btn = QPushButton()
            hapus_btn.setIcon(QIcon("assets/hapus.png"))  # Path ke ikon
            hapus_btn.setStyleSheet("""
                border-radius: 5px;
                padding: 5px;
            """)
            hapus_btn.clicked.connect(lambda _, nik=nik: self.hapus_data_warga(nik))
            self.table.setCellWidget(row, 1, hapus_btn)

    def make_add_button(self):
        btn = QPushButton()
        btn.setIcon(QIcon("assets/plus.png"))
        btn.setIconSize(QSize(40, 40))
        btn.setFixedSize(40, 40)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 20px;
                font-size: 40px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        btn.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        btn.clicked.connect(self.buka_form_tambah)
        self.tambahBtn = btn
        return btn

    def buka_export_popup(self):
        dialog = ExportPopup(self)
        if dialog.exec_() == QDialog.Accepted:
            filters = dialog.get_filters()
            attributes = dialog.get_selected_attributes()

            hasil = ambil_data_terfilter(filters, attributes)

            # Minta lokasi penyimpanan dari user
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                "Simpan File PDF",
                f"export_warga_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                "PDF Files (*.pdf)"
            )

            if file_path:
                export_ke_pdf(hasil, attributes, file_path)

    def buka_form_tambah(self):
        from ui.warga_kita.form_warga import FormPageWarga

        def kembali_dan_refresh():
                self.load_data_ke_tabel()  # 🔁 refresh isi tabel warga
                self.stacked_widget.setCurrentWidget(self)

        form = FormPageWarga(
        parent=self,
        kembali_callback=kembali_dan_refresh
    )
        self.stacked_widget.addWidget(form)
        self.stacked_widget.setCurrentWidget(form)

    def handle_search(self, keyword):
        # atau kalau pakai textChanged, bisa deteksi argumen otomatis
        if isinstance(keyword, str):
            keyword = keyword.lower()
        else:
            keyword = self.search_input.text().lower()

        for row in range(self.table.rowCount()):
            nama_item = self.table.item(row, 2)
            nik_item = self.table.item(row, 3)
            nkk_item = self.table.item(row, 4)

            if not nama_item or not nik_item:
                continue

            nama = nama_item.text().lower()
            nik = nik_item.text().lower()
            nkk = nkk_item.text().lower()

            visible = keyword in nama or keyword in nik or keyword in nkk
            self.table.setRowHidden(row, not visible)

    def kembali_dari_form(self):
        self.load_data_ke_tabel()
        self.stacked_widget.setCurrentWidget(self)

    def hapus_data_warga(self, nik):
        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah yakin ingin menghapus data NIK: {nik}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if konfirmasi == QMessageBox.Yes:
            hapus_warga(nik)
            self.load_data_ke_tabel()

    def edit_data_warga(self, data):
        from ui.warga_kita.form_warga import FormPageWarga

        def kembali_dan_refresh():
            self.load_data_ke_tabel()
            self.stacked_widget.setCurrentWidget(self)

        form = FormPageWarga(
            parent=self,
            data=data,
            kembali_callback=kembali_dan_refresh
        )
        self.stacked_widget.addWidget(form)
        self.stacked_widget.setCurrentWidget(form)