from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QFrame, QHBoxLayout, QGridLayout,
    QToolTip, QGraphicsDropShadowEffect
)
from PyQt5.QtChart import QChart, QChartView, QPieSeries, QPieSlice
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPainter, QFont, QBrush, QCursor

from controllers.kas_controller import KasController
from controllers.statistik_controller import get_data_kelompok_usia, get_data_gender


class HomePage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.setWindowTitle("RT-Kita")
        self.stacked_widget = stacked_widget
        self.kas_controller = KasController()

        self.layout_utama = QVBoxLayout(self)
        self.layout_utama.setContentsMargins(0, 0, 0, 0)
        self.layout_utama.setSpacing(0)

        self.buat_header()
        self.buat_konten()
        self.showFullScreen()

    def buat_header(self):
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("""
            QFrame {
                background-color: white;
            }
        """)
        header_layout = QVBoxLayout()
        title = QLabel("Dashboard")
        title.setStyleSheet("color: #3498db; font-size: 20px; font-weight: bold;")
        title.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        header_layout.addWidget(title)
        header.setLayout(header_layout)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 2)
        header.setGraphicsEffect(shadow)

        self.layout_utama.addWidget(header)

    def buat_konten(self):
        konten = QFrame()
        konten_layout = QVBoxLayout(konten)
        konten_layout.setContentsMargins(10, 10, 10, 10)
        konten_layout.setSpacing(10)

        konten_layout.addWidget(self.container_1())
        konten_layout.addWidget(self.container_2())

        self.layout_utama.addWidget(konten)

    def container_1(self):
        kotak_kas = QFrame()
        kotak_kas.setStyleSheet("""
            background-color: white;
            border-radius: 20px;
        """)
        kotak_kas.setFixedHeight(60)

        grid_layout = QGridLayout(kotak_kas)
        grid_layout.setContentsMargins(10, 5, 10, 5)
        grid_layout.setSpacing(5)

        total_kas = self.kas_controller.get_total_kas_saat_ini()

        label1 = QLabel("Jumlah Kas Warga")
        label2 = QLabel("|")
        self.label_total_kas = QLabel(f"Rp. {total_kas:,}")

        for label in (label1, label2, self.label_total_kas):
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet("font-size: 16px;")

        self.label_total_kas.setStyleSheet("font-weight: semi-bold; color: #2F80ED;")
        label1.setStyleSheet("color: #2F80ED; font-weight: semi-bold")
        label2.setStyleSheet("color: #2F80ED; font-weight: bold; font-size: 25px")

        grid_layout.addWidget(label1, 0, 0)
        grid_layout.addWidget(label2, 0, 1)
        grid_layout.addWidget(self.label_total_kas, 0, 2)
        grid_layout.setColumnStretch(0, 1)
        grid_layout.setColumnStretch(1, 0)
        grid_layout.setColumnStretch(2, 1)

        return kotak_kas

    def container_2(self):
        kotak_chart = QFrame()
        kotak_chart.setStyleSheet("background-color: white; border-radius: 20px;")
        kotak_chart.setMinimumHeight(500)

        layout = QVBoxLayout(kotak_chart)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        # === Ambil data statistik
        kelompok_usia = get_data_kelompok_usia()
        total_warga = sum(kelompok_usia.values())
        data_gender = get_data_gender()

        # === TOTAL WARGA ===
        total_widget = QFrame()
        total_widget.setStyleSheet("""
            QFrame {
                border: 1px solid #D1D3E2;
                border-radius: 12px;
                background-color: #ffffff;
            }
        """)

        total_layout = QHBoxLayout(total_widget)
        total_layout.setContentsMargins(15, 8, 15, 8)

        label_total = QLabel("Total Warga")
        jumlah_total = QLabel(str(total_warga))
        label_jiwa = QLabel("jiwa")

        for lbl in [label_total, jumlah_total, label_jiwa]:
            for lbl in [label_total, jumlah_total, label_jiwa]:
                lbl.setStyleSheet("""
                    background: transparent;
                    border: none;
                    font-size: 16px;
                """)

            jumlah_total.setStyleSheet("""
                background: transparent;
                border: none;
                font-weight: bold;
                font-size: 16px;
            """)

        total_layout.addStretch()
        total_layout.addWidget(label_total)
        total_layout.addWidget(jumlah_total)
        total_layout.addWidget(label_jiwa)
        total_layout.addStretch()

        layout.addWidget(total_widget, alignment=Qt.AlignHCenter)

        # === Dua Chart Sejajar ===
        chart_layout = QHBoxLayout()
        chart_layout.setSpacing(20)

        # === Chart Usia + Legend
        chart_usia_widget = QVBoxLayout()
        chart_usia_widget.addWidget(self.chart_usia(kelompok_usia, total_warga))
        chart_usia_widget.addWidget(self.buat_legend(
            kelompok_usia,
            {
                '0-5 Tahun': '#FFF886',
                '6-18 Tahun': '#B0F5DC',
                '19-59 Tahun': '#C1A5D4',
                '60 Tahun ke atas': '#36B9CC'
            }
        ))

        # === Chart Gender + Legend
        chart_gender_widget = QVBoxLayout()
        chart_gender_widget.addWidget(self.chart_gender(data_gender))
        chart_gender_widget.addWidget(self.buat_legend(
            data_gender,
            {
                'Laki-laki': '#36B9CC',
                'Perempuan': '#FFD3AC'
            }
        ))

        chart_layout.addLayout(chart_usia_widget)
        chart_layout.addLayout(chart_gender_widget)

        layout.addLayout(chart_layout)
        return kotak_chart

    def chart_usia(self, kelompok_usia, total_warga):
        series = QPieSeries()
        colors = {
            '0-5 Tahun': '#FFF886',
            '6-18 Tahun': '#B0F5DC',
            '19-59 Tahun': '#C1A5D4',
            '60 Tahun ke atas': '#36B9CC'
        }

        for label, jumlah in kelompok_usia.items():
            if jumlah == 0:
                continue
            persen = jumlah / total_warga * 100
            slice = series.append(f"{persen:.0f}%", jumlah)
            slice.setBrush(QColor(colors[label]))
            slice.setLabelVisible(True)
            slice.setLabelPosition(QPieSlice.LabelInsideHorizontal)
            slice.setLabelFont(QFont("Poppins", 9))
            slice.setLabelBrush(QBrush(QColor("#3C3C3C")))

            def show_tooltip(hovered, lbl=label, jml=jumlah):
                if hovered:
                    QToolTip.setFont(QFont("Poppins", 10))
                    QToolTip.showText(QCursor.pos(), f"{lbl}\nJumlah: {jml} warga")
            slice.hovered.connect(show_tooltip)

        series.setHoleSize(0.4)

        chart = QChart()
        chart.addSeries(series)
        chart.legend().setVisible(False)

        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.Antialiasing)
        chart_view.setMinimumSize(300, 300)
        return chart_view

    def chart_gender(self, data_gender):
        data_gender = get_data_gender()  # {'Laki-laki': 100, 'Perempuan': 120}
        total = sum(data_gender.values())

        series = QPieSeries()
        colors = {
            'Laki-laki': '#36B9CC',
            'Perempuan': '#FFD3AC'
        }

        for label, jumlah in data_gender.items():
            persen = jumlah / total * 100
            slice = series.append(f"{persen:.0f}%", jumlah)
            slice.setBrush(QColor(colors[label]))
            slice.setLabelVisible(True)
            slice.setLabelPosition(QPieSlice.LabelInsideHorizontal)
            slice.setLabelFont(QFont("Poppins", 9))
            slice.setLabelBrush(QBrush(QColor("#3C3C3C")))

            def show_tooltip(hovered, lbl=label, jml=jumlah):
                if hovered:
                    QToolTip.setFont(QFont("Poppins", 10))
                    QToolTip.showText(QCursor.pos(), f"{lbl}\nJumlah: {jml} warga")
            slice.hovered.connect(show_tooltip)
            
        series.setHoleSize(0.4)

        chart = QChart()
        chart.addSeries(series)
        chart.legend().setVisible(False)

        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.Antialiasing)
        chart_view.setMinimumSize(300, 300)
        return chart_view

    def buat_legend(self, data_dict, color_map):
        legend_widget = QWidget()
        legend_layout = QHBoxLayout()
        legend_layout.setSpacing(20)

        legend_layout.addStretch()  # push dari kiri

        for label, color in color_map.items():
            item_layout = QHBoxLayout()
            warna = QLabel()
            warna.setFixedSize(9, 9)
            warna.setStyleSheet(f"background-color: {color}; border-radius: 3px;")
            teks = QLabel(label)
            item_layout.setSpacing(6)
            teks.setStyleSheet("margin-left: 1px; font-size: 14px")
            item_layout.addWidget(warna)
            item_layout.addWidget(teks)
            legend_layout.addLayout(item_layout)

        legend_layout.addStretch()  # push dari kanan

        legend_widget.setLayout(legend_layout)
        legend_widget.setMaximumHeight(30)
        return legend_widget


    def update_info_box(self):
        total_kas = self.kas_controller.get_total_kas_saat_ini()
        self.label_total_kas.setText(f"Rp. {total_kas:,}")
