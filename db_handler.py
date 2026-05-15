import sqlite3
import hashlib
import os

DB_PATH = "scans.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create History Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS scan_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        tool_used TEXT,
        target TEXT,
        result TEXT
    )
    ''')
    
    # Create Users Table for basic Auth
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT
    )
    ''')
    
    conn.commit()
    return conn

def setup_admin_if_needed():
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username='admin'")
    if not cursor.fetchone():
        # Default password 'admin123'
        pass_hash = hashlib.sha256(b"admin123").hexdigest()
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", ('admin', pass_hash))
        conn.commit()
    conn.close()

def authenticate(username, password):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    pass_hash = hashlib.sha256(password.encode()).hexdigest()
    
    cursor.execute("SELECT * FROM users WHERE username=? AND password_hash=?", (username, pass_hash))
    user = cursor.fetchone()
    conn.close()
    return bool(user)

def save_scan(tool_used, target, result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO scan_history (tool_used, target, result) VALUES (?, ?, ?)", 
                   (tool_used, target, result))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, timestamp, tool_used, target FROM scan_history ORDER BY id DESC LIMIT 10")
    history = cursor.fetchall()
    conn.close()
    return history

# Initialize on import
setup_admin_if_needed()
