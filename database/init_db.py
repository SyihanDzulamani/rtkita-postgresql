import sqlite3
import os

def init_db():
    if not os.path.exists("data"):
        os.makedirs("data")

    conn = sqlite3.connect("data/database.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS warga (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            nik TEXT UNIQUE NOT NULL,
            nkk TEXT NOT NULL,
            jenis_kelamin TEXT,
            tempat_lahir TEXT,
            tanggal_lahir TEXT,
            agama TEXT,
            pendidikan TEXT,
            pekerjaan TEXT,
            status_perkawinan TEXT,
            status_hubungan TEXT,
            nama_ayah TEXT,
            nama_ibu TEXT,
            no_hp TEXT,
            gol_darah TEXT,
            pkh TEXT,
            kip TEXT,
            kis TEXT,
            status_hidup TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notulensi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT NOT NULL,
            judul TEXT NOT NULL,
            isi TEXT NOT NULL
        )
    ''')


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kas_transaksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_warga INTEGER,
            tahun INTEGER,
            bulan INTEGER,
            minggu INTEGER,              
            tanggal_bayar TEXT,          
            jumlah INTEGER DEFAULT 0,    
            FOREIGN KEY(id_warga) REFERENCES warga(id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pemasukan_lain (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT NOT NULL,
            keterangan TEXT,
            jumlah INTEGER NOT NULL,
            tahun INTEGER,
            bulan INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pengeluaran (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT NOT NULL,
            keterangan TEXT,
            jumlah INTEGER NOT NULL,
            tahun INTEGER,
            bulan INTEGER
        )
    ''')

    conn.commit()
    conn.close()
