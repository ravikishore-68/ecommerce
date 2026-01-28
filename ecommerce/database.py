import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("ecommerce.db")
cur = conn.cursor()

# ---------------- USERS TABLE ----------------
cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# ---------------- PRODUCTS TABLE ----------------
cur.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER
)
""")

# ---------------- ORDERS TABLE ----------------
cur.execute("""
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    product_name TEXT,
    price INTEGER
)
""")

conn.commit()
conn.close()

print("✅ Database and tables created successfully!")
