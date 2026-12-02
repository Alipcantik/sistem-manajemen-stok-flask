import sqlite3

DB_NAME = "stock.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kode TEXT UNIQUE NOT NULL,
            nama TEXT NOT NULL,
            jenis TEXT NOT NULL DEFAULT 'standar',
            harga REAL NOT NULL DEFAULT 0,
            jumlah_stok INTEGER NOT NULL DEFAULT 0,
            batas_menipis INTEGER NOT NULL DEFAULT 5,
            info_tambahan TEXT DEFAULT ''
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kode_barang TEXT NOT NULL,
            aksi TEXT NOT NULL,
            jumlah INTEGER NOT NULL,
            stok_akhir INTEGER NOT NULL,
            waktu TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()