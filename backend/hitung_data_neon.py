import os
import psycopg

conn = psycopg.connect(os.environ["NEON_DATABASE_URL"])

tables = [
    "auth_user",
    "website_berita",
    "website_agenda",
    "website_layanan",
    "website_pengurus",
    "website_profil",
    "website_tautanterkait",
    "website_pesanmasuk",
]

print("===== JUMLAH DATA NEON =====")

with conn.cursor() as cur:
    for table in tables:
        cur.execute(f'SELECT COUNT(*) FROM "{table}"')
        print(f"{table}: {cur.fetchone()[0]}")

conn.close()
