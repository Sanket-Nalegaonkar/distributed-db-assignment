import sqlite3
import threading

print_lock = threading.Lock()

def insert_user(user):
    id, name, email = user

    if not name or "@" not in email:
        with print_lock:
            print(f"[USERS] Skipped invalid record: {user}")
        return

    conn = sqlite3.connect("databases/users.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO users VALUES (?, ?, ?)", user)
    conn.commit()
    conn.close()

    with print_lock:
        print(f"[USERS] Inserted: {user}")

def insert_product(product):
    id, name, price = product

    if price <= 0:
        with print_lock:
            print(f"[PRODUCTS] Skipped invalid price: {product}")
        return

    conn = sqlite3.connect("databases/products.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO products VALUES (?, ?, ?)", product)
    conn.commit()
    conn.close()

    with print_lock:
        print(f"[PRODUCTS] Inserted: {product}")

def insert_order(order):
    id, user_id, product_id, quantity = order

    if quantity <= 0:
        with print_lock:
            print(f"[ORDERS] Skipped invalid quantity: {order}")
        return

    conn = sqlite3.connect("databases/orders.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", order)
    conn.commit()
    conn.close()

    with print_lock:
        print(f"[ORDERS] Inserted: {order}")
