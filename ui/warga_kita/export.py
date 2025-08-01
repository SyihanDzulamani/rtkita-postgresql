from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton,
    QLabel, QCheckBox
)

class ExportPopup(QDialog):
    def __init__(self, parent=None, export_callback=None):
        super().__init__(parent)
        self.setWindowTitle("Export Data Warga")
        self.setMinimumWidth(450)
        self.export_callback = export_callback
        self.filter_rows = []

        self.layout = QVBoxLayout(self)

        # === Area filter dinamis
        self.filter_container = QVBoxLayout()
        self.add_filter_row()  # Tambah baris filter pertama

        tambah_filter_btn = QPushButton("➕ Tambah Filter")
        tambah_filter_btn.clicked.connect(self.add_filter_row)

        self.layout.addWidget(QLabel("Filter Data:"))
        self.layout.addLayout(self.filter_container)
        self.layout.addWidget(tambah_filter_btn)

        # === Pilih atribut
        self.layout.addWidget(QLabel("Pilih Atribut untuk Diexport:"))
        self.attribute_checks = []
        for attr in ["Nama", "NIK", "NKK", "Jenis Kelamin", "TTL", "Agama", "Pendidikan", "Jenis Pekerjaan", "Golongan Darah", "KIP", "PKH", "KIS"]:
            cb = QCheckBox(attr)
            cb.setChecked(True)
            self.attribute_checks.append(cb)
            self.layout.addWidget(cb)

        # === Tombol aksi
        button_row = QHBoxLayout()
        export_btn = QPushButton("Export")
        cancel_btn = QPushButton("Batal")
        export_btn.clicked.connect(self.handle_export)
        cancel_btn.clicked.connect(self.reject)
        button_row.addWidget(export_btn)
        button_row.addWidget(cancel_btn)

        self.layout.addLayout(button_row)

    def add_filter_row(self):
        # Field dan value yang tersedia
        fields = ["Pendidikan", "KIP", "PKH", "KIS", "Jenis Kelamin"]
        values_map = {
            "Pendidikan": ["Belum Sekolah","SD/Sederajat", "SMP/SLTP/Sederajat", "SMA/SLTA/Sederajat", "Diploma", "S1", "S2", "S3"],
            "KIP": ["Ya", "Tidak"],
            "PKH": ["Ya", "Tidak"],
            "KIS": ["Ya", "Tidak"],
            "Jenis Kelamin": ["Laki-laki", "Perempuan"],
            "Agama": ["Islam", "Kristen", "Hindu", "Buddha","Konghucu"]

        }

        row_layout = QHBoxLayout()
        field_combo = QComboBox()
        field_combo.addItems(fields)
        value_combo = QComboBox()
        value_combo.addItems(values_map[fields[0]])  # Default: Golongan Darah

        # Update value_combo sesuai field yang dipilih
        def update_values(index):
            selected = field_combo.currentText()
            value_combo.clear()
            value_combo.addItems(values_map[selected])

        field_combo.currentIndexChanged.connect(update_values)

        remove_btn = QPushButton("❌")
        remove_btn.setFixedWidth(30)
        remove_btn.clicked.connect(lambda: self.remove_filter_row(row_layout))

        row_layout.addWidget(field_combo)
        row_layout.addWidget(value_combo)
        row_layout.addWidget(remove_btn)

        self.filter_container.addLayout(row_layout)
        self.filter_rows.append((row_layout, field_combo, value_combo))

    def remove_filter_row(self, layout):
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        self.filter_container.removeItem(layout)
        self.filter_rows = [
            row for row in self.filter_rows if row[0] != layout
        ]

    def get_filters(self):
        return [
            (field.currentText(), value.currentText())
            for _, field, value in self.filter_rows
        ]

    def get_selected_attributes(self):
        return [cb.text() for cb in self.attribute_checks if cb.isChecked()]

    def handle_export(self):
        if self.export_callback:
            filters = self.get_filters()
            attributes = self.get_selected_attributes()
            self.export_callback(filters, attributes)
        self.accept()

    def get_selected_options(self):
        filters = self.get_filters()
        attributes = self.get_selected_attributes()
        return filters, attributes
