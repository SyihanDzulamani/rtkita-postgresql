from database.db_connection import get_connection
from datetime import datetime

def get_data_kelompok_usia():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT tanggal_lahir FROM warga")
    data = cursor.fetchall()
    conn.close()

    kelompok = {
        '0-5 Tahun': 0,
        '6-18 Tahun': 0,
        '19-59 Tahun': 0,
        '60 Tahun ke atas': 0
    }

    now = datetime.now()
    for (tgl_lahir,) in data:
        if not tgl_lahir:
            continue
        try:
            umur = (now - datetime.strptime(tgl_lahir, "%Y-%m-%d")).days // 365
            if umur <= 5:
                kelompok['0-5 Tahun'] += 1
            elif umur <= 18:
                kelompok['6-18 Tahun'] += 1
            elif umur <= 59:
                kelompok['19-59 Tahun'] += 1
            else:
                kelompok['60 Tahun ke atas'] += 1
        except Exception as e:
            print("Format tanggal error:", tgl_lahir, "->", e)
            continue

    return kelompok

def get_data_gender():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT jenis_kelamin, COUNT(*) 
        FROM warga 
        GROUP BY jenis_kelamin
    """)
    hasil = cursor.fetchall()
    conn.close()

    data = {
        'Laki-laki': 0,
        'Perempuan': 0
    }

    for jenis_kelamin, jumlah in hasil:
        if not jenis_kelamin:
            continue
        jk = jenis_kelamin.strip().lower()

        if jk in ['l', 'laki-laki', 'laki laki']:
            data['Laki-laki'] += jumlah
        elif jk in ['p', 'perempuan']:
            data['Perempuan'] += jumlah

    return data
