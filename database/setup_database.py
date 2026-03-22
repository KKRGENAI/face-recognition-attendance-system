"""
============================================================
Database Setup Script
Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

HOW TO RUN (only once before first use):
    python database/setup_database.py

WHAT IT CREATES:
    - attendance.db (SQLite database file)
    - Tables: students, attendance
"""

import sqlite3
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATABASE_PATH


def setup_database():
    """Create database and tables."""
    print("=" * 55)
    print("  DATABASE SETUP")
    print("  KKR GenAI Innovations")
    print("=" * 55)

    # Create database directory if it doesn't exist
    db_dir = os.path.dirname(DATABASE_PATH)
    os.makedirs(db_dir, exist_ok=True)

    print(f"\n📁 Database location: {DATABASE_PATH}")

    # Connect to database (creates file if not exists)
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # ── Create students table ───────────────────────────────────────
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            registered_date DATE DEFAULT CURRENT_DATE,
            registered_time DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    print("✅ Table created: students")

    # ── Create attendance table ─────────────────────────────────────
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            name TEXT NOT NULL,
            date DATE NOT NULL,
            time TIME NOT NULL,
            status TEXT DEFAULT 'Present',
            UNIQUE(student_id, date)
        )
    """)
    print("✅ Table created: attendance")

    # ── Create settings table ───────────────────────────────────────
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    """)

    # Insert default settings
    cursor.execute("""
        INSERT OR IGNORE INTO settings (key, value)
        VALUES ('organization', 'KKR GenAI Innovations'),
               ('website', 'https://kkrgenaiinnovations.com/'),
               ('setup_date', DATE('now'))
    """)
    print("✅ Table created: settings")

    conn.commit()
    conn.close()

    print("\n" + "=" * 55)
    print("✅ Database setup complete!")
    print("=" * 55)
    print("\nYou can now:")
    print("  1. Register faces: python register_face.py")
    print("  2. Start system:   python main.py")
    print("  3. Generate report: python report_generator.py")


if __name__ == "__main__":
    setup_database()
