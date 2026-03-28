# database.py
import sqlite3

conn = sqlite3.connect("prices.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT,
    price REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

def save_price(url, price):
    cursor.execute("INSERT INTO prices (url, price) VALUES (?, ?)", (url, price))
    conn.commit()

def get_last_price(url):
    cursor.execute("SELECT price FROM prices WHERE url=? ORDER BY timestamp DESC LIMIT 1", (url,))
    result = cursor.fetchone()
    return result[0] if result else None