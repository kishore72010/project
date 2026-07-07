import sqlite3

def connect():
    return sqlite3.connect("disaster.db")

def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperature REAL,
        rainfall REAL,
        earthquake REAL,
        risk TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_record(data, risk):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO records (temperature, rainfall, earthquake, risk)
    VALUES (?, ?, ?, ?)
    """, (data["temperature"], data["rainfall"], data["earthquake"], risk))

    conn.commit()
    conn.close()