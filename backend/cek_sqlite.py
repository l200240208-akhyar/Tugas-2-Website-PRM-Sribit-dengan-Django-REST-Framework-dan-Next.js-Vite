import sqlite3

db = sqlite3.connect("db.sqlite3")

tables = [
    "website_berita",
    "website_agenda",
    "website_layanan",
    "website_pengurus",
    "website_profil",
    "website_tautanterkait",
    "website_pesanmasuk",
]

print("===== JUMLAH DATA SQLITE =====")

for table in tables:
    exists = db.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table,)
    ).fetchone()

    if exists:
        count = db.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
        print(f"{table}: {count}")
    else:
        print(f"{table}: TABEL TIDAK DITEMUKAN")

db.close()
