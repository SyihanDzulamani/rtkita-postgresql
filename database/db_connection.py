import sqlite3
import os

def get_connection():
    # Pastikan folder data/ sudah ada
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Buat koneksi ke file database
    conn = sqlite3.connect("data/database.db")
    return conn
