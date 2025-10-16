<<<<<<< HEAD
import sqlite3
import os

db_path = os.path.join("data", "admissions.db")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
    print("✅ 'photo' column added successfully.")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        print("⚠️ Column 'photo' already exists. No changes made.")
    else:
        print("❌ Unexpected error:", e)

conn.commit()
=======
import sqlite3
import os

db_path = os.path.join("data", "admissions.db")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE admissions ADD COLUMN photo TEXT")
    print("✅ 'photo' column added successfully.")
except sqlite3.OperationalError as e:
    if "duplicate column name" in str(e):
        print("⚠️ Column 'photo' already exists. No changes made.")
    else:
        print("❌ Unexpected error:", e)

conn.commit()
>>>>>>> e2214972d111e97a1dcd46a0e1c2e53a5ae707b5
conn.close()