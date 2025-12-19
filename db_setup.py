import sqlite3
import os

DB_PATH = "databases"

def create_users_db():
    conn = sqlite3.connect(f"{DB_PATH}/users.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER,
            name TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()

def create_products_db():
    conn = sqlite3.connect(f"{DB_PATH}/products.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER,
            name TEXT,
            price REAL
        )
    """)
    conn.commit()
    conn.close()

def create_orders_db():
    conn = sqlite3.connect(f"{DB_PATH}/orders.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER,
            user_id INTEGER,
            product_id INTEGER,
            quantity INTEGER
        )
    """)
    conn.commit()
    conn.close()

def setup():
    if not os.path.exists(DB_PATH):
        os.mkdir(DB_PATH)

    create_users_db()
    create_products_db()
    create_orders_db()
