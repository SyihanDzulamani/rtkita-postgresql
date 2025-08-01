from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QStackedWidget
from PyQt5.QtGui import QFont
from ui.dashboard.sidebar import Sidebar
from ui.dashboard.home import HomePage
from ui.warga_kita.warga import WargaPage
from ui.kas_kita.kas import KasPage
from ui.notulensi.notulensi import NotulensiPage
from database.init_db import init_db


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RT-Kita")
        self.showMaximized()
        # self.showMinimized()

        # === Buat stacked_widget utama
        self.stacked_widget = QStackedWidget()

        # Buat halaman-halaman
        self.home_page = HomePage(self.stacked_widget)
        self.warga_page = WargaPage(stacked_widget=self.stacked_widget)
        self.kas_page = KasPage(self.stacked_widget)
        self.notulensi_page = NotulensiPage(self.stacked_widget)

        # Connect sinyal kas_page ke home_page
        self.kas_page.kas_diupdate.connect(self.home_page.update_info_box)

        # Tambahkan ke stacked_widget dalam urutan yang benar
        self.stacked_widget.addWidget(self.home_page)       # index 0
        self.stacked_widget.addWidget(self.warga_page)      # index 1
        self.stacked_widget.addWidget(self.kas_page)        # index 2
        self.stacked_widget.addWidget(self.notulensi_page)  # index 3

        # === Sidebar navigasi
        self.sidebar = Sidebar(self.stacked_widget)

        # === Koneksikan tombol di sidebar ke fungsi refresh
        self.sidebar.btn_home.clicked.connect(self.tampilkan_home_page)
        self.sidebar.btn_warga.clicked.connect(self.tampilkan_warga_page)
        self.sidebar.btn_kas.clicked.connect(self.tampilkan_kas_page)
        self.sidebar.btn_notulensi.clicked.connect(self.tampilkan_notulensi_page)

        # === Layout utama
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.sidebar)
        layout.addWidget(self.stacked_widget)

    # === Fungsi navigasi dengan refresh
    def tampilkan_home_page(self):
        self.stacked_widget.setCurrentWidget(self.home_page)

    def tampilkan_warga_page(self):
        self.stacked_widget.setCurrentWidget(self.warga_page)

    def tampilkan_kas_page(self):
        print("👉 Halaman Kas dibuka, data di-refresh")

        self.kas_page.load_data()  # ✅ ini trigger refresh
        self.stacked_widget.setCurrentIndex(2)
    
    def tampilkan_notulensi_page(self):
        self.stacked_widget.setCurrentWidget(self.notulensi_page)


if __name__ == "__main__":
    import sys
    init_db()  # Inisialisasi database

    app = QApplication(sys.argv)
    app.setFont(QFont("Poppins", 14))

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
