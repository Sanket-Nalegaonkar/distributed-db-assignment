import threading
from data import USERS, PRODUCTS, ORDERS
from db_setup import setup
from inserter import insert_user, insert_product, insert_order

def run_threads(data, target):
    threads = []
    for item in data:
        t = threading.Thread(target=target, args=(item,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

if __name__ == "__main__":
    setup()

    print("\n--- Inserting Users ---")
    run_threads(USERS, insert_user)

    print("\n--- Inserting Products ---")
    run_threads(PRODUCTS, insert_product)

    print("\n--- Inserting Orders ---")
    run_threads(ORDERS, insert_order)

    print("\n✔ All insertions completed successfully")
