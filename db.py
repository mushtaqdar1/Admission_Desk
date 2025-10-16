<<<<<<< HEAD
import sqlite3
import os

def init_db():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "data", "admissions.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            dob TEXT,
            gender TEXT,
            course TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            photo TEXT
        )
    """)
    conn.commit()
    return conn

def save_admission(data):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO admissions (name, dob, gender, course, email, phone, address, photo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["name"], data["dob"], data["gender"], data["course"],
        data["email"], data["phone"], data["address"], data["photo"]
    ))
    conn.commit()

def update_admission(data):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE admissions SET
            name = ?, dob = ?, gender = ?, course = ?,
            address = ?, photo = ?
        WHERE email = ? OR phone = ?
    """, (
        data["name"], data["dob"], data["gender"], data["course"],
        data["address"], data["photo"], data["email"], data["phone"]
    ))
    conn.commit()

def admission_exists(email, phone):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admissions WHERE email = ? OR phone = ?", (email, phone))
    return cursor.fetchone() is not None

import sqlite3
conn = sqlite3.connect("data/admissions.db")
cursor = conn.cursor()
# cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
# conn.commit()
# conn.close()

try:
    cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        pass  # Column already exists
    else:
        raise
    conn.commit()
=======
import sqlite3
import os

def init_db():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "data", "admissions.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            dob TEXT,
            gender TEXT,
            course TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            photo TEXT
        )
    """)
    conn.commit()
    return conn

def save_admission(data):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO admissions (name, dob, gender, course, email, phone, address, photo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["name"], data["dob"], data["gender"], data["course"],
        data["email"], data["phone"], data["address"], data["photo"]
    ))
    conn.commit()

def update_admission(data):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE admissions SET
            name = ?, dob = ?, gender = ?, course = ?,
            address = ?, photo = ?
        WHERE email = ? OR phone = ?
    """, (
        data["name"], data["dob"], data["gender"], data["course"],
        data["address"], data["photo"], data["email"], data["phone"]
    ))
    conn.commit()

def admission_exists(email, phone):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admissions WHERE email = ? OR phone = ?", (email, phone))
    return cursor.fetchone() is not None

import sqlite3
conn = sqlite3.connect("data/admissions.db")
cursor = conn.cursor()
# cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
# conn.commit()
# conn.close()

try:
    cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        pass  # Column already exists
    else:
        raise
    conn.commit()
>>>>>>> e2214972d111e97a1dcd46a0e1c2e53a5ae707b5
conn.close()