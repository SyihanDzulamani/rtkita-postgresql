from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QFrame,
    QTableWidget, QTableWidgetItem, QCheckBox, QGraphicsDropShadowEffect,
    QMessageBox, QMenu, QAction, QInputDialog, QScrollArea, QDialog, QLineEdit
)
from PyQt5.QtGui import QIcon, QColor
from PyQt5.QtCore import Qt, QSize, pyqtSignal
from controllers.kas_controller import KasController
from datetime import datetime
from functools import partial
from ui.kas_kita.form_pemasukan_lain import FormPemasukanLain
from ui.kas_kita.form_pengeluaran import FormPengeluaran
from ui.kas_kita.riwayat_transaksi import RiwayatTransaksiPage


class KasPage(QWidget):
    kas_diupdate = pyqtSignal()
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.controller = KasController()
        self.tahun_aktif = datetime.now().year
        self.bulan_saat_ini = datetime.now().month
        self.konten_tahun = {}
        self.tables_per_tahun = {}
        self.bulan_buttons_per_tahun = {}

        # === Scroll Area (didefinisikan lebih awal agar tidak error saat tambah_container_tahun)
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout()
        self.scroll_layout.setSpacing(20)
        self.scroll_content.setLayout(self.scroll_layout)
        self.scroll_area.setWidget(self.scroll_content)

        # === Muat semua tahun dari database
        list_tahun = self.controller.get_list_tahun_tersedia()
        for tahun in list_tahun:
            self.tambah_container_tahun(tahun)

        # === Otomatis aktifkan bulan saat ini untuk tahun aktif
        if self.tahun_aktif in self.bulan_buttons_per_tahun:
            bulan_index = self.bulan_saat_ini - 1
            buttons = self.bulan_buttons_per_tahun[self.tahun_aktif]
            if 0 <= bulan_index < len(buttons):
                buttons[bulan_index].setChecked(True)
                data_kas = self.controller.ambil_data_kepala_keluarga(self.bulan_saat_ini, self.tahun_aktif)
                self.populate_table(data_kas, self.tahun_aktif)

        # === Layout utama
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(15)

        # === Header
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("background-color: white;")
        header_layout = QVBoxLayout()
        title = QLabel("Data Kas")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold; margin:0px;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        header_layout.addWidget(title)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0,0,0,50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        # === Info Box Total Kas, Pemasukan, Pengeluaran
        info_layout = QHBoxLayout()
        info_layout.setSpacing(20)
        self.label_total_kas = QLabel("Rp. 0")
        self.label_pemasukan = QLabel("Rp. 0")
        self.label_pengeluaran = QLabel("Rp. 0")
        info_layout.addWidget(self.create_info_box("Total Kas", self.label_total_kas, "#2980b9"))
        info_layout.addWidget(self.create_info_box("Pemasukkan Bulan Ini", self.label_pemasukan, "#27ae60"))
        info_layout.addWidget(self.create_info_box("Pengeluaran Bulan Ini", self.label_pengeluaran, "#c0392b"))

        # === Tombol tambah di kiri bawah
        tambah_layout = QHBoxLayout()
        tambah_layout.setContentsMargins(10, 0, 0, 10)
        tambah_btn = QPushButton()
        tambah_btn.setIcon(QIcon("assets/kas_btn.png"))
        tambah_btn.setIconSize(QSize(40, 40))
        tambah_btn.setFixedSize(40, 40)
        tambah_btn.setStyleSheet("""
            border: none;
            color: transparent;
        """)

        menu = QMenu()
        action_tambah_tahun = QAction("🗓️ Tambah Tahun Baru", self)
        action_tambah_pemasukan = QAction("➕ Tambah Pemasukan Lain", self)
        action_tambah_pengeluaran = QAction("➖ Tambah Pengeluaran", self)
        action_riwayat = QAction("📋 Riwayat Transaksi", self)

        action_tambah_tahun.triggered.connect(self.buka_tambah_tahun)
        action_tambah_pemasukan.triggered.connect(self.buka_form_pemasukan_lain)
        action_tambah_pengeluaran.triggered.connect(self.buka_form_pengeluaran)
        action_riwayat.triggered.connect(self.buka_riwayat_transaksi)

        menu.addAction(action_tambah_tahun)
        menu.addAction(action_tambah_pemasukan)
        menu.addAction(action_tambah_pengeluaran)
        menu.addAction(action_riwayat)

        tambah_btn.setMenu(menu)
        tambah_layout.addWidget(tambah_btn, alignment=Qt.AlignLeft)

        # === Susun ke main layout
        main_layout.addWidget(header)
        main_layout.addLayout(info_layout)
        main_layout.addWidget(self.scroll_area)
        main_layout.addLayout(tambah_layout)
        self.setLayout(main_layout)

        # === Update info box awal
        self.update_info_box()


    def create_info_box(self, title, label_value, color):
        box = QFrame()
        box.setFixedSize(200, 80)
        box.setStyleSheet(f"""
            QFrame {{
                border: 2px solid {color};
                border-radius: 10px;
                background-color: white;
            }}
        """)
        layout = QVBoxLayout()
        label_title = QLabel(title)
        label_title.setAlignment(Qt.AlignCenter)
        label_title.setStyleSheet("color: gray; font-size: 15px; border: 0px;")
        label_value.setAlignment(Qt.AlignCenter)
        label_value.setStyleSheet(f"font-size: 15px; font-weight: bold; color: {color}; border: none")
        layout.addWidget(label_title)
        layout.addWidget(label_value)
        box.setLayout(layout)
        return box

    def buka_tambah_tahun(self):
        tahun, ok = QInputDialog.getInt(self, "Tambah Tahun Baru", "Masukkan tahun:")
        if ok:
            if tahun in self.konten_tahun:
                QMessageBox.information(self, "Sudah Ada", f"Tahun {tahun} telah tersedia.")
            else:
                self.tambah_container_tahun(tahun)
                QMessageBox.information(self, "Berhasil", f"Tahun {tahun} telah ditambahkan.")

    def tambah_container_tahun(self, tahun):
        if tahun in self.konten_tahun:
            QMessageBox.information(self, "Info", f"Tahun {tahun} sudah tersedia.")
            return

        # === Container tahun
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 0px;
                border-radius: 12px;
            }
        """)
        container.setMinimumHeight(550)

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(15, 15, 15, 15)
        container_layout.setSpacing(10)

        # === Header (Tahun + Search)
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(10)

        tahun_label = QLabel(str(tahun))
        tahun_label.setStyleSheet("font-weight: bold; font-size: 16px; color: #2c3e50;")
        tahun_label.setAlignment(Qt.AlignLeft)

        search_input = QLineEdit()
        search_input.setPlaceholderText("Cari kepala keluarga...")
        search_input.setFixedHeight(35)
        search_input.setStyleSheet("""
            QLineEdit {
                border-radius: 15px;
                border: 1px solid #ccc;
                padding: 5px 10px;
                background-color: #f9f9f9;
            }
        """)
        search_input.textChanged.connect(lambda keyword: self.handle_search_kas(tahun, keyword))

        # Simpan input search ke dict jika perlu
        if not hasattr(self, "search_inputs_per_tahun"):
            self.search_inputs_per_tahun = {}
        self.search_inputs_per_tahun[tahun] = search_input

        header_layout.addWidget(tahun_label)
        header_layout.addStretch()
        header_layout.addWidget(search_input)
        container_layout.addLayout(header_layout)

        # === Bar Bulan
        bulan_layout = QHBoxLayout()
        bulan_buttons = []
        bulan_list = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agt", "Sep", "Okt", "Nov", "Des"]

        for nama_bulan in bulan_list:
            btn = QPushButton(nama_bulan)
            btn.setCheckable(True)
            btn.setStyleSheet("""
                QPushButton {
                    padding: 5px 10px;
                    border: none;
                    background-color: #ecf0f1;
                    border-radius: 6px;
                }
                QPushButton:checked {
                    background-color: #3498db;
                    color: white;
                }
            """)
            btn.clicked.connect(partial(self.handle_bulan_clicked, tahun, btn))
            bulan_buttons.append(btn)
            bulan_layout.addWidget(btn)

        self.bulan_buttons_per_tahun[tahun] = bulan_buttons
        container_layout.addLayout(bulan_layout)

        # === Tabel kas
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(["No", "Kepala Keluarga", "NKK", "Minggu 1", "Minggu 3"])
        table.setColumnWidth(0, 50)
        table.setColumnWidth(1, 530)
        table.setColumnWidth(2, 200)
        table.setColumnWidth(3, 150)
        table.setColumnWidth(4, 150)
        table.verticalHeader().setVisible(False)
        table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border-radius: 10px;
            }
        """)
        self.tables_per_tahun[tahun] = table
        container_layout.addWidget(table)

        # Tambahkan container ke layout utama scroll
        self.scroll_layout.addWidget(container)
        self.konten_tahun[tahun] = container

        # Auto-select bulan sekarang jika tahun sekarang
        if tahun == datetime.now().year:
            bulan_index = datetime.now().month - 1
            bulan_buttons[bulan_index].setChecked(True)
            data_kas = self.controller.ambil_data_kepala_keluarga(datetime.now().month, tahun)
            self.populate_table(data_kas, tahun)

    def handle_search_kas(self, tahun, keyword):
        keyword = keyword.lower()
        table = self.tables_per_tahun.get(tahun)
        if not table:
            return

        for row in range(table.rowCount()):
            nama_item = table.item(row, 1)  # Kepala Keluarga
            nkk_item = table.item(row, 2)

            if not nama_item or not nkk_item:
                continue

            nama = nama_item.text().lower()
            nkk = nkk_item.text().lower()

            visible = keyword in nama or keyword in nkk
            table.setRowHidden(row, not visible)

    
    def handle_bulan_clicked(self, tahun, clicked_btn):
        # Uncheck semua tombol bulan untuk tahun tersebut
        for btn in self.bulan_buttons_per_tahun[tahun]:
            btn.setChecked(False)

        clicked_btn.setChecked(True)
        nama_bulan = clicked_btn.text()
        bulan = self.bulan_to_angka(nama_bulan)

        data_kas = self.controller.ambil_data_kepala_keluarga(bulan, tahun)
        self.populate_table(data_kas, tahun)

        self.tahun_aktif = tahun  # Update tahun aktif
        self.bulan_saat_ini = bulan  # Update bulan aktif
        self.update_info_box()

    def populate_table(self, data, tahun):
        table = self.tables_per_tahun.get(tahun)
        if not table:
            return

        table.setRowCount(len(data))
        for row, item in enumerate(data):
            no_item = QTableWidgetItem(str(row + 1))
            no_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row, 0, no_item)

            nama_item = QTableWidgetItem(item["nama"])
            nama_item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            table.setItem(row, 1, nama_item)
            
            nkk_item = QTableWidgetItem(item["nkk"])
            nkk_item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            table.setItem(row, 2, nkk_item)

            # === Checkbox Minggu 1
            checkbox1 = QCheckBox()
            checkbox1.setChecked(item["minggu1"])
            checkbox1.setStyleSheet("margin: 0px;")  # Bersihin margin biar rapi
            checkbox1.stateChanged.connect(
                partial(self.handle_checkbox_changed, item["id_warga"], 1)
            )

            widget1 = QWidget()
            layout1 = QHBoxLayout(widget1)
            layout1.setContentsMargins(0, 0, 0, 0)
            layout1.setAlignment(Qt.AlignCenter)
            layout1.addWidget(checkbox1)
            table.setCellWidget(row, 3, widget1)

            # === Checkbox Minggu 3
            checkbox3 = QCheckBox()
            checkbox3.setChecked(item["minggu3"])
            checkbox3.setStyleSheet("margin: 0px;")
            checkbox3.stateChanged.connect(
                partial(self.handle_checkbox_changed, item["id_warga"], 3)
            )

            widget3 = QWidget()
            layout3 = QHBoxLayout(widget3)
            layout3.setContentsMargins(0, 0, 0, 0)
            layout3.setAlignment(Qt.AlignCenter)
            layout3.addWidget(checkbox3)
            table.setCellWidget(row, 4, widget3)

    def refresh_data_kas(self):
        bulan_nama = self.get_bulan_terpilih()
        if bulan_nama is None:
            return
        bulan = self.bulan_to_angka(bulan_nama)

        data_kas = self.controller.ambil_data_kepala_keluarga(bulan, self.tahun_aktif)
        self.populate_table(data_kas, self.tahun_aktif)


    def handle_checkbox_changed(self, id_warga, minggu_ke, state):
        print(f"[DEBUG] Checkbox changed: id={id_warga}, minggu={minggu_ke}, state={state}")
        bulan = self.get_bulan_terpilih()
        if bulan is None:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Silakan pilih bulan terlebih dahulu sebelum melakukan checklist pembayaran kas.",
                QMessageBox.Ok
            )
            return

        tanggal_bayar = datetime.now().strftime("%Y-%m-%d")
        bulan_num = self.bulan_to_angka(bulan)

        if state == Qt.Checked:
            self.controller.tambah_transaksi(id_warga, self.tahun_aktif, bulan_num, minggu_ke, tanggal_bayar, 5000)
            print(f"✅ Tambah transaksi ID {id_warga} untuk tahun {self.tahun_aktif}")

        else:
            self.controller.hapus_transaksi(id_warga, self.tahun_aktif, bulan_num, minggu_ke)
            print(f"❌ Hapus transaksi ID {id_warga} untuk tahun {self.tahun_aktif}")
        self.update_info_box()

        self.kas_diupdate.emit()

    def get_bulan_terpilih(self):
        buttons = self.bulan_buttons_per_tahun.get(self.tahun_aktif, [])
        for btn in buttons:
            if btn.isChecked():
                return btn.text()
        return None

    def bulan_to_angka(self, nama_bulan):
        mapping = {
            "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
            "Mei": 5, "Jun": 6, "Jul": 7, "Agt": 8,
            "Sep": 9, "Okt": 10, "Nov": 11, "Des": 12
        }
        return mapping.get(nama_bulan, 0)
    
    def update_info_box(self):
        # Gunakan bulan dan tahun nyata untuk pemasukkan/pengeluaran bulan ini
        bulan_sekarang = datetime.now().month
        tahun_sekarang = datetime.now().year

        # Untuk saldo total, tetap pakai total semua transaksi
        total_semua = self.controller.get_total_kas_saat_ini()

        # Hitung pemasukan & pengeluaran hanya dari bulan saat ini (real time)
        total_kas_transaksi = self.controller.get_total_kas_transaksi(tahun_sekarang, bulan_sekarang)
        total_lain = self.controller.get_total_pemasukan_lain(tahun_sekarang, bulan_sekarang)
        total_pengeluaran = self.controller.get_total_pengeluaran(tahun_sekarang, bulan_sekarang)

        total_pemasukan = total_kas_transaksi + total_lain

        # Update UI
        self.label_total_kas.setText(f"Rp. {total_semua:,}")
        self.label_pemasukan.setText(f"Rp. {total_pemasukan:,}")
        self.label_pengeluaran.setText(f"Rp. {total_pengeluaran:,}")

    def load_data(self):
        self.refresh_data_kas()
        self.update_info_box()

    def buka_form_pengeluaran(self):
        dialog = FormPengeluaran(self)
        if dialog.exec_():
            self.update_info_box()
            
    def buka_riwayat_transaksi(self):
        self.riwayat_page = RiwayatTransaksiPage(self.stacked_widget)
        self.stacked_widget.addWidget(self.riwayat_page)
        self.stacked_widget.setCurrentWidget(self.riwayat_page)
   
    def buka_form_pemasukan_lain(self):
        popup = FormPemasukanLain(self)
        if popup.exec_() == QDialog.Accepted:
            self.update_info_box()
