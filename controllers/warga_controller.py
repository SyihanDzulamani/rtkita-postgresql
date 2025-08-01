from database.db_connection import get_connection

def tambah_warga(nama, nik, nkk, jk, tempat_lahir, tanggal_lahir, agama, pendidikan, pekerjaan,
                 status_perkawinan, status_hubungan, nama_ayah, nama_ibu, gol_darah,no_hp, pkh, kip, kis, status_hidup):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO warga 
            (nama, nik, nkk, jenis_kelamin, tempat_lahir, tanggal_lahir, agama, pendidikan, pekerjaan,
             status_perkawinan, status_hubungan, nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (nama, nik, nkk, jk, tempat_lahir, tanggal_lahir, agama, pendidikan, pekerjaan,
              status_perkawinan, status_hubungan, nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup))
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal menambahkan data warga: {e}")
        raise
    finally:
        conn.close()


def update_warga(nama, nik, nkk, jk, tempat_lahir, tanggal_lahir, agama,
                  pendidikan, pekerjaan, status_perkawinan, status_hubungan, 
                  nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE warga SET
                nama = ?, nkk = ?, jenis_kelamin = ?, tempat_lahir = ?, tanggal_lahir = ?, agama = ?,
                pendidikan = ?, pekerjaan = ?, status_perkawinan = ?, status_hubungan = ?, nama_ayah = ?,
                nama_ibu = ?, gol_darah = ?, no_hp =?, pkh = ?, kip = ?, kis = ?, status_hidup = ?
            WHERE nik = ?
        """, (nama, nkk, jk, tempat_lahir, tanggal_lahir, agama, pendidikan,
              pekerjaan, status_perkawinan, status_hubungan, nama_ayah, nama_ibu, gol_darah, no_hp, pkh, kip, kis, status_hidup, nik))
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal memperbarui data warga: {e}")
        raise
    finally:
        conn.close()

def hapus_warga(nik):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM warga WHERE nik = ?", (nik,))
        conn.commit()
    except Exception as e:
        print(f"[ERROR] Gagal menghapus data warga: {e}")
        raise
    finally:
        conn.close()

def get_semua_warga():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM warga ORDER BY nama ASC")
        rows = cursor.fetchall()
        return rows
    except Exception as e:
        print(f"[ERROR] Gagal mengambil data warga: {e}")
        return []  # atau bisa raise kalau kamu mau tampilkan error di UI
    finally:
        conn.close()


