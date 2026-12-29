import os
import psycopg

conn = psycopg.connect(os.environ["NEON_DATABASE_URL"])

with conn.cursor() as cur:
    cur.execute("""
        SELECT tablename
        FROM pg_tables
        WHERE schemaname = 'public'
        ORDER BY tablename
    """)

    tables = [row[0] for row in cur.fetchall()]

    print("===== HASIL RESTORE NEON =====")
    print("JUMLAH TABEL:", len(tables))
    print("DAFTAR TABEL:")
    for table in tables:
        print("-", table)

    cur.execute("""
        SELECT app, COUNT(*)
        FROM django_migrations
        GROUP BY app
        ORDER BY app
    """)

    print("\n===== MIGRASI DJANGO =====")
    for app, count in cur.fetchall():
        print(f"{app}: {count}")

conn.close()
