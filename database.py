import json
import os

UPLOADS_DIR = "uploads"
USERS_FILE = "users.json"
BOOKS_FILE = "books.json"
ORDERS_FILE = "orders.json"


def init_db():
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    for file_path in [USERS_FILE, BOOKS_FILE, ORDERS_FILE]:
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump([], f, indent=2)


def _load_json(file_path):
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            return data if isinstance(data, list) else []
        except json.JSONDecodeError:
            return []


def _save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def save_user(user_data):
    users = _load_json(USERS_FILE)
    users.append(user_data)
    _save_json(USERS_FILE, users)


def load_books():
    return _load_json(BOOKS_FILE)


def save_book(book_data):
    books = load_books()
    books.append(book_data)
    _save_json(BOOKS_FILE, books)


def update_book_quantity(book_id, new_qty):
    books = load_books()
    for book in books:
        if book.get("id") == book_id:
            book["quantity"] = max(0, new_qty)
            break
    _save_json(BOOKS_FILE, books)


def update_book(book_id, new_price, new_qty, new_description):
    books = load_books()
    for book in books:
        if book.get("id") == book_id:
            book["price"] = float(new_price)
            book["quantity"] = max(0, int(new_qty))
            book["description"] = new_description
            break
    _save_json(BOOKS_FILE, books)


def delete_book(book_id):
    books = load_books()
    remaining_books = []
    for book in books:
        if book.get("id") == book_id:
            for img_path in book.get("images", []):
                if img_path and os.path.exists(img_path):
                    try:
                        os.remove(img_path)
                    except OSError:
                        pass
        else:
            remaining_books.append(book)
    _save_json(BOOKS_FILE, remaining_books)


def load_orders():
    return _load_json(ORDERS_FILE)


def save_order(order_data):
    orders = load_orders()
    orders.append(order_data)
    _save_json(ORDERS_FILE, orders)