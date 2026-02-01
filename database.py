import sqlite3
from datetime import date
import hashlib

DB_NAME = 'items.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            expiry_date DATE,
            quantity INTEGER,
            added_on TEXT DEFAULT CURRENT_DATE,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

def add_user(full_name, username, email, password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (full_name, username, email, password_hash) VALUES (?, ?, ?, ?)",
        (full_name, username, email, password_hash)
    )
    conn.commit()
    conn.close()

def authenticate_user(username, password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, email, full_name FROM users WHERE username = ? AND password_hash = ?",
        (username, password_hash)
    )
    user = cur.fetchone()
    conn.close()
    return user

def add_item(user_id, name, expiry, quantity):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO items (user_id, item_name, expiry_date, quantity) VALUES (?, ?, ?, ?)",
        (user_id, name, expiry, quantity)
    )
    conn.commit()
    conn.close()

def get_all_items(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM items WHERE user_id = ?", (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

def get_item_by_id(user_id, item_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM items WHERE id = ? AND user_id = ?", (item_id, user_id))
    row = cur.fetchone()
    conn.close()
    return row

def update_item(user_id, item_id, name, expiry, quantity):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE items SET item_name = ?, expiry_date = ?, quantity = ? WHERE id = ? AND user_id = ?",
        (name, expiry, quantity, item_id, user_id)
    )
    conn.commit()
    conn.close()

def get_expired_items(user_id):
    today = date.today().isoformat()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM items WHERE user_id = ? AND expiry_date < ?",
        (user_id, today)
    )
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_item(user_id, item_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM items WHERE id = ? AND user_id = ?", (item_id, user_id))
    conn.commit()
    conn.close()
