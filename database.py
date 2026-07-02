import sqlite3

def create_database():
    conn = sqlite3.connect("grocery.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS grocery (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT NOT NULL,
        category TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        expiry_date TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

create_database()