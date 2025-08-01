from database.db_connection import get_connection
from reportlab.lib.pagesizes import A4, landscape, portrait
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os
from datetime import datetime

# Pemetaan nama label UI ke nama kolom database
FIELD_MAPPING = {
    "Golongan Darah": "gol_darah",
    "KIP": "kip",
    "PKH": "pkh",
    "KIS": "kis",
    "Pendidikan": "pendidikan",
    "Jenis Kelamin": "jenis_kelamin",
    "Nama": "nama",
    "NIK": "nik",
    "NKK": "nkk",
    "TTL": "tanggal_lahir",
    "Agama": "agama",
    "Jenis Pekerjaan": "pekerjaan",
    "Nama Ayah": "nama_ayah",
    "Nama Ibu": "nama_ibu"
}

def ambil_data_terfilter(filters, selected_attrs):
    kolom_yang_diambil = [FIELD_MAPPING.get(attr, attr) for attr in selected_attrs]
    kolom_sql = ", ".join(kolom_yang_diambil)

    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Jika tidak ada filter, ambil semua data
        if not filters:
            query = f"SELECT {kolom_sql} FROM warga"
            cursor.execute(query)
        else:
            # Query dinamis dengan multiple filter AND
            where_clauses = []
            values = []
            for field, value in filters:
                kolom = FIELD_MAPPING.get(field)
                if kolom:
                    where_clauses.append(f"{kolom} = ?")
                    values.append(value)

            where_sql = " AND ".join(where_clauses)
            query = f"SELECT {kolom_sql} FROM warga WHERE {where_sql}"
            cursor.execute(query, values)

        rows = cursor.fetchall()
        return rows
    except Exception as e:
        print(f"[ERROR] Gagal mengambil data terfilter: {e}")
        return []
    finally:
        conn.close()



def export_ke_pdf(data, headers, file_path):
    if len(headers) > 8:
        pagesize = landscape(A4)
    else:
        pagesize = portrait(A4)

    doc = SimpleDocTemplate(file_path, pagesize=pagesize)
    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("Laporan Data Warga", styles['Title']))
    elements.append(Spacer(1, 12))

    # Tambah nomor urut
    table_data = [[f"{i+1}"] + list(row) for i, row in enumerate(data)]
    headers_with_no = ["No"] + headers
    table_data.insert(0, headers_with_no)

    t = Table(table_data)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
    ]))

    elements.append(t)
    doc.build(elements)
