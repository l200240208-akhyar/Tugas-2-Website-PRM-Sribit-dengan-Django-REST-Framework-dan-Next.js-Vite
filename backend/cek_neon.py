import os
import psycopg

conn = psycopg.connect(
    os.environ["NEON_DATABASE_URL"],
    connect_timeout=20
)

print("KONEKSI: BERHASIL")
print("DATABASE:", conn.info.dbname)
print("USER:", conn.info.user)

with conn.cursor() as cur:
    cur.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name
    """)

    tables = cur.fetchall()

print("JUMLAH TABEL PUBLIC:", len(tables))
print("DAFTAR TABEL:", [row[0] for row in tables])

conn.close()
