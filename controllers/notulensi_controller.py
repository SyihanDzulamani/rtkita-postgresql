from database.db_connection import get_connection

def tambah_notulensi(tanggal, judul, isi):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO notulensi 
            (tanggal, judul, isi)
            VALUES (?, ?, ?)
        ''', (tanggal, judul, isi))
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal menambahkan notulensi: {e}")
        raise
    finally:
        conn.close()


def update_notulensi(id, tanggal, judul, isi):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE notulensi SET
                tanggal = ?, judul = ?, isi = ?
            WHERE id = ?
        """, (tanggal, judul, isi, id))  # <- pastikan id ada di sini
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal memperbarui data notulensi: {e}")
        raise
    finally:
        conn.close()

def hapus_notulensi(id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM notulensi WHERE id = ?", (id,))
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal menghapus notulensi: {e}")
        raise
    finally:
        conn.close()

import sqlite3

def get_all_notulensi():
    conn = sqlite3.connect("data/database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, tanggal, judul, isi FROM notulensi ORDER BY tanggal DESC")
    results = cursor.fetchall()
    conn.close()
    return results


