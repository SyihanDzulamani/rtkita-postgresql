from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QComboBox,
    QPushButton, QHBoxLayout, QDateEdit, QLabel, QFrame,
    QGraphicsDropShadowEffect, QSizePolicy, QScrollArea
)
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtGui import (QColor, QFont)
from PyQt5.QtCore import Qt, QDate
from controllers.warga_controller import tambah_warga, update_warga

class NoScrollComboBox(QComboBox):
    def wheelEvent(self, event):
        if self.view().isVisible():  # Boleh scroll kalau dropdown terbuka
            super().wheelEvent(event)
        else:
            event.ignore()

class CustomDateEdit(QDateEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setCalendarPopup(True)
        
        # Perlebar kalender agar tidak kepotong Sabtu/Minggu
        calendar = self.calendarWidget()
        if calendar:
            calendar.setMinimumWidth(300)
            calendar.setStyleSheet("""
                QCalendarWidget QAbstractItemView {
                    font-size: 10px;
                    padding: 4px;
                }
            """)

    def wheelEvent(self, event):
        # Mencegah scroll mengubah tanggal
        event.ignore()      

class FormPageWarga(QWidget):
    def __init__(self, parent=None, data=None, kembali_callback=None):
        super().__init__(parent)
        self.kembali_callback = kembali_callback
        self.is_edit = data is not None
       
        font = QFont("Poppins", 14)
        self.setFont(font)

        # ===== MAIN LAYOUT =====
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ===== HEADER =====
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("QFrame { background-color: white; }")
        header_layout = QVBoxLayout()
        title = QLabel("Tambah Data Warga" if not self.is_edit else "Edit Data Warga")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        header_layout.addWidget(title)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(10)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        main_layout.addWidget(header)

        # ===== SCROLL AREA =====
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        # ===== FORM CONTAINER =====
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 20px;
            }

            QLineEdit, QTextEdit, QDateEdit, QComboBox {
                border: 2px solid #3498db;
                border-radius: 6px;
                padding: 6px;
                font-size: 14px;
            }

            QLineEdit:focus, QTextEdit:focus, QDateEdit:focus, QComboBox:focus {
                border: 2px solid #2c3e50;
            }

            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border-left: none;
                background-color: #ffffff;
            }

            QComboBox::down-arrow {
                image: url(assets/arrow.png);
                width: 15px;
                height: 15px;
            }
                                
            QDateEdit::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border-left: none;
                background-color: #ffffff;
            }

            QDateEdit::down-arrow {
                image: url(assets/date.png);
                width: 18px;
                height: 18px;
            }
        """)


        container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, 3)
        container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(container)
        form_inputs = QVBoxLayout()
        form_inputs.setSpacing(1)

        # Helper untuk tambah field
        def add_field(parent_layout, label_text, widget):
            label = QLabel(label_text)
            label.setAlignment(Qt.AlignLeft)

            # Bungkus input doang pakai wrapper, kasih padding kiri
            input_wrapper = QVBoxLayout()
            input_wrapper.setContentsMargins(20, 0, 20, 0)  # input mundur ke kanan
            input_wrapper.addWidget(widget)

            # Bungkus semuanya secara vertikal
            field_layout = QVBoxLayout()
            field_layout.setContentsMargins(0, 0, 0, 0)  # jarak antar field
            field_layout.setSpacing(0)
            field_layout.addWidget(label)
            
            # Tambahkan input wrapper (yang udah dimundurin)
            input_container = QWidget()
            input_container.setLayout(input_wrapper)
            field_layout.addWidget(input_container)

            container = QWidget()
            container.setLayout(field_layout)
            parent_layout.addWidget(container)

        # ===== INPUTS =====
        self.namaInput = QLineEdit()
        self.nikInput = QLineEdit()
        self.nkkInput = QLineEdit()
        self.jkInput = NoScrollComboBox()
        self.jkInput.addItems(["-","Laki-laki", "Perempuan"])
        self.tempatLahirInput = QLineEdit()
        self.tanggalLahirInput = CustomDateEdit()
        self.tanggalLahirInput.setDisplayFormat("dd-MM-yyyy")
        self.tanggalLahirInput.setCalendarPopup(True)
        self.tanggalLahirInput.setDate(QDate.currentDate())
        self.agamaInput = NoScrollComboBox()
        self.agamaInput.addItems(["Islam", "Kristen", "Katolik", "Hindu", "Buddha", "Konghucu"])
        self.pendidikanInput = NoScrollComboBox()
        self.pendidikanInput.addItems(["Belum Sekolah","SD", "SMP", "SMA", "D1", "D2", "D3", "S1", "S2", "S3"])
        self.pekerjaanInput = NoScrollComboBox()
        self.pekerjaanInput.addItems(["-","Belum/Tidak Bekerja", "Mengurus Rumah Tangga", "Pelajar/Mahasiswa", "Anggota BPK", "Anggota DPD", "Anggota DPR-RI", "Anggota DPRD Kabupaten/Kota", "Anggota DPRD Provinsi", "Anggota Kabinet", "Anggota Mahkamah Konstitusi", "Apoteker", "Artis", "Bidan", "Bupati", "Buruh Harian Lepas", "Buruh Nelayan/Perikanan", "Buruh Peternakan", "Buruh Tani/Perkebunan", "Dokter", "Dosen", "Dosen Swasta", "Duta Besar", "Gubernur", "Guru", "Guru Swasta", "Imam Masjid", "Industri", "Karyawan BUMD", "Karyawan BUMN", "Karyawan Honorer", "Karyawan Swasta", "Kepolisian RI (POLRI)", "Konstruksi", "Mekanik", "Montir", "Nelayan/Perikanan", "Pastor", "Pegawai Negeri Sipil (PNS)", "Pelaut", "Pedagang Asongan", "Pedagang Keliling", "Penambang", "Penata Busana", "Penata Rambut", "Penata Rias", "Pembantu Rumah Tangga", "Pengrajin", "Pensiunan", "Perawat", "Perdagangan", "Petani/Pekebun", "Peternak", "Penyiar Radio", "Penyiar Televisi", "Presiden", "Psikiater/Psikolog", "Seniman", "Sopir", "Tentara Nasional Indonesia (TNI)", "Tukang Batu", "Tukang Cukur", "Tukang Gigi", "Tukang Jahit", "Tukang Kayu", "Tukang Las/Pandai Besi", "Tukang Listrik", "Tukang Sol Sepatu", "Transportasi", "Wakil Bupati", "Wakil Gubernur", "Wakil Presiden", "Wakil Walikota", "Walikota", "Wartawan", "Wirausaha", "Wiraswasta", "Pendeta"])
        self.statusPerkawinanInput = NoScrollComboBox()
        self.statusPerkawinanInput.addItems(["-","Kawin", "Tidak Kawin"])
        self.statusHubunganInput = NoScrollComboBox()
        self.statusHubunganInput.addItems(["-","Kepala Keluarga", "Anak", "Istri"])
        self.namaAyahInput = QLineEdit()
        self.namaIbuInput = QLineEdit()
        self.golDarahInput = NoScrollComboBox()
        self.golDarahInput.addItems(["-","A", "B", "AB", "O"])
        self.noHpInput = QLineEdit()
        self.pkhInput = NoScrollComboBox()
        self.pkhInput.addItems(["-","Ya", "Tidak"])
        self.kipInput = NoScrollComboBox()
        self.kipInput.addItems(["-","Ya", "Tidak"])
        self.kisInput = NoScrollComboBox()
        self.kisInput.addItems(["-","Ya", "Tidak"])
        self.statusHidupInput = NoScrollComboBox()
        self.statusHidupInput.addItems(["-","Hidup", "Meninggal"])

        # Tambahkan semua input ke layout
        add_field(form_inputs, "Nama Lengkap", self.namaInput)
        add_field(form_inputs,"NIK", self.nikInput)
        add_field(form_inputs,"NKK", self.nkkInput)
        add_field(form_inputs,"Jenis Kelamin", self.jkInput)
        add_field(form_inputs,"Tempat Lahir", self.tempatLahirInput)
        add_field(form_inputs,"Tanggal Lahir", self.tanggalLahirInput)
        add_field(form_inputs,"Agama", self.agamaInput)
        add_field(form_inputs,"Pendidikan", self.pendidikanInput)
        add_field(form_inputs,"Jenis Pekerjaan", self.pekerjaanInput)
        add_field(form_inputs,"Status Perkawinan", self.statusPerkawinanInput)
        add_field(form_inputs,"Status Hubungan dalam Keluarga", self.statusHubunganInput)
        add_field(form_inputs,"Nama Ayah", self.namaAyahInput)
        add_field(form_inputs,"Nama Ibu", self.namaIbuInput)
        add_field(form_inputs,"Golongan Darah", self.golDarahInput)
        add_field(form_inputs,"No HP", self.noHpInput)
        add_field(form_inputs,"PKH", self.pkhInput)
        add_field(form_inputs,"KIP", self.kipInput)
        add_field(form_inputs,"KIS", self.kisInput)
        add_field(form_inputs,"Status Hidup", self.statusHidupInput)

        if self.is_edit:
            self.isi_data_lama(data)

        container_layout.addLayout(form_inputs)

        # ===== BUTTONS =====
        button_layout = QHBoxLayout()
        batal_btn = QPushButton("Batal")
        simpan_btn = QPushButton("Simpan")
        batal_btn.clicked.connect(self.kembali)
        simpan_btn.clicked.connect(self.simpan_data)
        button_layout.addStretch()
        button_layout.addWidget(batal_btn)
        button_layout.addWidget(simpan_btn)
        container_layout.addLayout(button_layout)

        scroll_layout.addWidget(container)
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)

    def kembali(self):
        if self.kembali_callback:
            self.kembali_callback()

    def simpan_data(self):
        nama = self.namaInput.text()
        nik = self.nikInput.text()
        nkk = self.nkkInput.text()
        jk = self.jkInput.currentText()
        tempat_lahir = self.tempatLahirInput.text()
        tanggal_lahir = self.tanggalLahirInput.date().toString("yyyy-MM-dd")
        agama = self.agamaInput.currentText()
        pendidikan = self.pendidikanInput.currentText()
        pekerjaan = self.pekerjaanInput.currentText()
        status_perkawinan = self.statusPerkawinanInput.currentText()
        status_hubungan = self.statusHubunganInput.currentText()
        nama_ayah = self.namaAyahInput.text()
        nama_ibu = self.namaIbuInput.text()
        gol_darah = self.golDarahInput.currentText()
        no_hp = self.noHpInput.text()
        pkh = self.pkhInput.currentText()
        kip = self.kipInput.currentText()
        kis = self.kisInput.currentText()
        status_hidup = self.statusHidupInput.currentText()

        if not nik or not nama:
                QMessageBox.warning(self, "Data Tidak Lengkap", "Mohon isi semua data wajib, terutama NIK dan Nama.")
                return

        try:
            if self.is_edit:
                update_warga(
                    nama, nik, nkk, jk, tempat_lahir, tanggal_lahir, agama,
                    pendidikan, pekerjaan, status_perkawinan, status_hubungan,
                    nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup
                )
                QMessageBox.information(self, "Berhasil", "Data warga berhasil diperbarui!")
            else:
                tambah_warga(
                    nama, nik, nkk, jk, tempat_lahir, tanggal_lahir, agama,
                    pendidikan, pekerjaan, status_perkawinan, status_hubungan,
                    nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup
                )
                QMessageBox.information(self, "Berhasil", "Data warga berhasil ditambahkan!")

            if self.kembali_callback:
                self.kembali_callback()

        except Exception as e:
            print("[ERROR] Gagal menyimpan data warga:", e)
            QMessageBox.critical(self, "Gagal", f"Gagal menyimpan data warga.\n\n{str(e)}")
            try:
                data = {
                    "nama": self.namaInput.text(),
                    "nik": self.nikInput.text(),
                    "nkk": self.nkkInput.text(),
                    "jk": self.jkInput.currentText(),
                    "tempat_lahir": self.tempatLahirInput.text(),
                    "tanggal_lahir": self.tanggalLahirInput.date().toString("yyyy-MM-dd"),
                    "agama": self.agamaInput.currentText(),
                    "pendidikan": self.pendidikanInput.currentText(),
                    "pekerjaan": self.pekerjaanInput.currentText(),
                    "status_perkawinan": self.statusPerkawinanInput.currentText(),
                    "status_hubungan": self.statusHubunganInput.currentText(),
                    "nama_ayah": self.namaAyahInput.text(),
                    "nama_ibu": self.namaIbuInput.text(),
                    "gol_darah": self.golDarahInput.currentText(),
                    "no_hp": self.noHpInput.text(),
                    "pkh": self.pkhInput.currentText(),
                    "kip": self.kipInput.currentText(),
                    "kis": self.kisInput.currentText(),
                    "status_hidup": self.statusHidupInput.currentText(),
                }

                if self.is_edit:
                    update_warga(**data)
                else:
                    tambah_warga(**data)

                if self.kembali_callback:
                    self.kembali_callback()

            except Exception as e:
                print("[ERROR] Gagal menyimpan data warga:", e)

    def isi_data_lama(self, data):
        self.namaInput.setText(data[1])
        self.nikInput.setText(data[2])
        self.nikInput.setReadOnly(True)
        self.nkkInput.setText(data[3])
        self.jkInput.setCurrentText(data[4])
        self.tempatLahirInput.setText(data[5])
        self.tanggalLahirInput.setDate(QDate.fromString(data[6], "yyyy-MM-dd"))
        self.agamaInput.setCurrentText(data[7])
        self.pendidikanInput.setCurrentText(data[8])
        self.pekerjaanInput.setCurrentText(data[9])
        self.statusPerkawinanInput.setCurrentText(data[10])
        self.statusHubunganInput.setCurrentText(data[11])
        self.namaAyahInput.setText(data[12])
        self.namaIbuInput.setText(data[13])
        self.golDarahInput.setCurrentText(data[15])
        self.noHpInput.setText(data[14])
        self.pkhInput.setCurrentText(data[16])
        self.kipInput.setCurrentText(data[17])
        self.kisInput.setCurrentText(data[18])
        self.statusHidupInput.setCurrentText(data[19])

    def is_form_valid(self):
        required_fields = [
            self.namaInput.text(),
            self.nikInput.text(),
            self.nkkInput.text(),
            self.tempatLahirInput.text(),
            self.pekerjaanInput.currentText(),
            self.namaAyahInput.text(),
            self.namaIbuInput.text()
        ]
    
        return all(field.strip() != "" for field in required_fields)
    
