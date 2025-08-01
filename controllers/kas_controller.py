import sqlite3
from database.db_connection import get_connection
from datetime import datetime
from PyQt5.QtGui import QIntValidator

class KasController:
    def __init__(self):
        self.conn = get_connection()
        self.conn.row_factory = sqlite3.Row  # kalau kamu ingin pakai nama kolom
        self.cur = self.conn.cursor()

    def ambil_data_kepala_keluarga(self, bulan, tahun):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT w.id, w.nama, w.nkk,
                EXISTS (
                    SELECT 1 FROM kas_transaksi kt 
                    WHERE kt.id_warga = w.id AND kt.minggu = 1 AND kt.bulan = ? AND kt.tahun = ?
                ) AS minggu1,
                EXISTS (
                    SELECT 1 FROM kas_transaksi kt 
                    WHERE kt.id_warga = w.id AND kt.minggu = 3 AND kt.bulan = ? AND kt.tahun = ?
                ) AS minggu3
            FROM warga w
            WHERE status_hubungan = 'Kepala Keluarga'
            ORDER BY nama ASC
        """
        cursor.execute(query, (bulan, tahun, bulan, tahun))
        results = cursor.fetchall()
        conn.close()

        data = []
        for row in results:
            id_warga, nama, nkk, minggu1, minggu3 = row
            data.append({
                "id_warga": id_warga,
                "nama": nama,
                "nkk": nkk,
                "minggu1": bool(minggu1),
                "minggu3": bool(minggu3)
            })
        return data


    def tambah_transaksi(self, id_warga, tahun, bulan, minggu, tanggal_bayar, jumlah=10000):
        print(f"[DB] INSERT id={id_warga} tahun={tahun} bulan={bulan} minggu={minggu}")
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO kas_transaksi (id_warga, tahun, bulan, minggu, tanggal_bayar, jumlah)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (id_warga, tahun, bulan, minggu, tanggal_bayar, jumlah))
        conn.commit()
        conn.close()

    def hapus_transaksi(self, id_warga, tahun, bulan, minggu):
        print(f"[DB] HAPUS id={id_warga} tahun={tahun} bulan={bulan} minggu={minggu}")    
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            DELETE FROM kas_transaksi
            WHERE id_warga = ? AND tahun = ? AND bulan = ? AND minggu = ?
        """, (id_warga, tahun, bulan, minggu))
        conn.commit()
        conn.close()

    def get_total_kas_transaksi(self, tahun, bulan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(jumlah) FROM kas_transaksi 
            WHERE strftime('%Y', tanggal_bayar) = ? AND strftime('%m', tanggal_bayar) = ?
        """, (str(tahun), f"{bulan:02}"))  # bulan harus dua digit: 01, 02, ..., 12
        result = cursor.fetchone()[0]
        conn.close()
        return result or 0

    
    def get_total_pemasukan_lain(self, tahun, bulan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(jumlah) FROM pemasukan_lain
            WHERE tahun = ? AND bulan = ?
        """, (tahun, bulan))
        result = cursor.fetchone()[0]
        conn.close()
        return result if result else 0

    def get_total_pengeluaran(self, tahun, bulan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(jumlah) FROM pengeluaran
            WHERE tahun = ? AND bulan = ?
        """, (tahun, bulan))
        result = cursor.fetchone()[0]
        conn.close()
        return result if result else 0
    
    def get_list_tahun_tersedia(self):
        self.cur.execute("SELECT DISTINCT tahun FROM kas_transaksi ORDER BY tahun DESC")
        rows = self.cur.fetchall()
        return [row["tahun"] for row in rows]

    def get_total_kas_saat_ini(self):
        conn = get_connection()
        cursor = conn.cursor()

        # Total dari kas warga
        cursor.execute("SELECT SUM(jumlah) FROM kas_transaksi")
        total_kas_warga = cursor.fetchone()[0] or 0

        # Total dari pemasukan lain
        cursor.execute("SELECT SUM(jumlah) FROM pemasukan_lain")
        total_lain = cursor.fetchone()[0] or 0

        # Total pengeluaran
        cursor.execute("SELECT SUM(jumlah) FROM pengeluaran")
        total_pengeluaran = cursor.fetchone()[0] or 0

        conn.close()

        # Total saldo kas saat ini
        return (total_kas_warga + total_lain) - total_pengeluaran

    def tambah_pemasukan_lain(self, tanggal, keterangan, jumlah, tahun, bulan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pemasukan_lain (tanggal, keterangan, jumlah, tahun, bulan)
            VALUES (?, ?, ?, ?, ?)
        """, (tanggal, keterangan, jumlah, tahun, bulan))
        conn.commit()
        conn.close()

    def tambah_pengeluaran(self, keterangan, jumlah):
        from datetime import datetime
        tanggal = datetime.now().strftime("%Y-%m-%d")
        bulan = datetime.now().month
        tahun = datetime.now().year

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pengeluaran (tanggal, keterangan, jumlah, tahun, bulan)
            VALUES (?, ?, ?, ?, ?)
        """, (tanggal, keterangan, jumlah, tahun, bulan))
        conn.commit()
        conn.close()

     
    def get_only_int_validator(self):
        return QIntValidator(0, 999999999)   

    def get_riwayat_kas():
        conn = sqlite3.connect("data/database.db")  # sesuaikan path DB kamu
        c = conn.cursor()

        # Contoh: ambil semua transaksi kas dari minggu 1 dan minggu 3
        c.execute("""
            SELECT kt.tanggal_bayar, w.nama, 
                CASE 
                    WHEN kt.minggu = 1 THEN 'Minggu 1'
                    WHEN kt.minggu = 3 THEN 'Minggu 3'
                    ELSE 'Lainnya'
                END as keterangan,
                kt.jumlah, kt.tahun, kt.bulan
            FROM kas_transaksi kt
            JOIN warga w ON kt.id_warga = w.id
            ORDER BY kt.tanggal_bayar DESC
        """)
        data = c.fetchall()
        conn.close()
        return data

    def get_riwayat_pemasukan_lain():
        conn = sqlite3.connect("data/database.db")
        c = conn.cursor()
        c.execute("""
            SELECT tanggal, keterangan, jumlah, tahun, bulan
            FROM pemasukan_lain
            ORDER BY tanggal DESC
        """)
        data = c.fetchall()
        conn.close()
        return data

    def get_riwayat_pengeluaran():
        conn = sqlite3.connect("data/database.db")
        c = conn.cursor()
        c.execute("""
            SELECT tanggal, keterangan, jumlah, tahun, bulan
            FROM pengeluaran
            ORDER BY tanggal DESC
        """)
        data = c.fetchall()
        conn.close()
        return data


   
