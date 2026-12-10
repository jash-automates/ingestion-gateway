import sqlite3


def open_notebook(path):
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.execute("CREATE TABLE IF NOT EXISTS seen (seal TEXT PRIMARY KEY)")
    return conn


def record_ticket(conn, seal):
    try:
        conn.execute("INSERT INTO seen (seal) VALUES (?)", (seal,))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
