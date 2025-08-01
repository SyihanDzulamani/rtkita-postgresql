from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, QHBoxLayout, QDateEdit, QLabel, QFrame,
    QGraphicsDropShadowEffect, QSizePolicy, QScrollArea, QMessageBox, QTextEdit
)
from PyQt5.QtGui import QColor, QFont
from PyQt5.QtCore import Qt, QDate, QPointF

from controllers.notulensi_controller import tambah_notulensi, update_notulensi
import ui.notulensi.notulensi as notulensi_module  # Hindari circular import


class CustomDateEdit(QDateEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setCalendarPopup(True)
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
        event.ignore()  # Nonaktifkan scroll ubah tanggal


class FormNotulensi(QWidget):
    def __init__(self, stacked_widget, data=None, callback=None):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.is_edit = data is not None
        self.data_lama = data
        self.callback = callback

        self.setFont(QFont("Poppins", 14))
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ===== HEADER =====
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("QFrame { background-color: white; }")
        header_layout = QVBoxLayout()
        title = QLabel("Form Tambah Notulensi" if not self.is_edit else "Form Edit Notulensi")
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

        # ===== FORM AREA DENGAN SCROLL =====
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        form_container = QFrame()
        form_container.setStyleSheet("""
             QFrame {
            background-color: white;
            border-radius: 10px;
            padding: 20px;
        }

        QLineEdit, QTextEdit, QDateEdit {
            border: 2px solid #3498db;
            border-radius: 6px;
            padding: 6px;
            font-size: 14px;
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

        QLineEdit:focus, QTextEdit:focus, QDateEdit:focus {
            border: 2px solid #2c3e50;
        }
        """)
        form_container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setOffset(QPointF(0, 3))
        shadow.setColor(QColor(0, 0, 0, 80))
        form_container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(form_container)
        form_inputs = QVBoxLayout()
        form_inputs.setSpacing(1)

        def add_field(parent, label_text, widget):
            label = QLabel(label_text)
            label.setAlignment(Qt.AlignLeft)

            input_wrapper = QVBoxLayout()
            input_wrapper.setContentsMargins(20, 0, 20, 0)
            input_wrapper.addWidget(widget)

            input_container = QWidget()
            input_container.setLayout(input_wrapper)

            field_layout = QVBoxLayout()
            field_layout.setContentsMargins(0, 0, 0, 0)
            field_layout.setSpacing(0)
            field_layout.addWidget(label)
            field_layout.addWidget(input_container)

            field_wrapper = QWidget()
            field_wrapper.setLayout(field_layout)
            parent.addWidget(field_wrapper)

        # ===== INPUTS =====
        self.tanggalInput = CustomDateEdit()
        self.tanggalInput.setDisplayFormat("dd-MM-yyyy")
        self.tanggalInput.setDate(QDate.currentDate())

        self.judulInput = QLineEdit()
        self.isiInput = QTextEdit()
        self.isiInput.setStyleSheet("""
            QTextEdit {
                border: 2px solid #3498db;
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
            }
            QTextEdit:focus {
                border: 2px solid #2c3e50;
            }
        """)

        add_field(form_inputs, "Tanggal", self.tanggalInput)
        add_field(form_inputs, "Tema Rapat", self.judulInput)
        add_field(form_inputs, "Catatan rapat", self.isiInput)

        if self.is_edit:
            self.isi_data_lama()

        container_layout.addLayout(form_inputs)

        # ===== BUTTON =====
        button_layout = QHBoxLayout()
        batal_btn = QPushButton("Batal")
        simpan_btn = QPushButton("Simpan")
        batal_btn.clicked.connect(self.kembali_ke_notulensi)
        simpan_btn.clicked.connect(self.simpan_data)
        button_layout.addStretch()
        button_layout.addWidget(batal_btn)
        button_layout.addWidget(simpan_btn)
        container_layout.addLayout(button_layout)

        scroll_layout.addWidget(form_container)
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)

    def isi_data_lama(self):
        self.tanggalInput.setDate(QDate.fromString(self.data_lama["tanggal"], "dd-MM-yyyy"))
        self.judulInput.setText(self.data_lama["judul"])
        self.isiInput.setPlainText(self.data_lama["isi"])

    def simpan_data(self):
        tanggal = self.tanggalInput.date().toString("dd-MM-yyyy")
        judul = self.judulInput.text()
        isi = self.isiInput.toPlainText()

        if not judul or not isi:
            QMessageBox.warning(self, "Data Tidak Lengkap", "Mohon isi semua data wajib.")
            return

        try:
            if self.is_edit:
                update_notulensi(self.data_lama["id"], tanggal, judul, isi)
            else:
                tambah_notulensi(tanggal, judul, isi)

            msg = QMessageBox()
            msg.setIcon(QMessageBox.Information)
            msg.setWindowTitle("Sukses")
            msg.setText("Data berhasil disimpan.")
            msg.setStandardButtons(QMessageBox.Ok)
            if msg.exec_() == QMessageBox.Ok:
                if self.callback:
                    self.callback()  
                self.kembali_ke_notulensi()
        except Exception as e:
            QMessageBox.critical(self, "Gagal", f"Gagal menyimpan data.\n\n{str(e)}")

    def kembali_ke_notulensi(self):
        for i in range(self.stacked_widget.count()):
            widget = self.stacked_widget.widget(i)
            if isinstance(widget, notulensi_module.NotulensiPage):
                widget.load_notulensi()
                self.stacked_widget.setCurrentWidget(widget)
                break
