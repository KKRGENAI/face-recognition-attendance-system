"""
============================================================
Web Dashboard - Flask Application
Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

HOW TO RUN:
    python app.py

THEN OPEN IN BROWSER:
    http://localhost:5000

PAGES:
    /           - Home dashboard with today's attendance
    /register   - Register new face (form-based)
    /attendance - View attendance records
    /report     - Download attendance reports
"""

from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import os
import csv
from datetime import datetime, date
from config import DATABASE_PATH, ATTENDANCE_RECORDS_DIR, KNOWN_FACES_DIR, SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY


# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────

def get_db_connection():
    """Get database connection."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def get_today_attendance():
    """Get today's attendance from CSV."""
    today = str(date.today())
    csv_file = os.path.join(ATTENDANCE_RECORDS_DIR, f"attendance_{today}.csv")

    present_students = []
    if os.path.exists(csv_file):
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            present_students = list(reader)

    return present_students


def get_all_students():
    """Get all registered students."""
    students = []
    if os.path.exists(KNOWN_FACES_DIR):
        for folder_name in os.listdir(KNOWN_FACES_DIR):
            folder_path = os.path.join(KNOWN_FACES_DIR, folder_name)
            if os.path.isdir(folder_path):
                parts = folder_name.split('_', 1)
                if len(parts) >= 2:
                    students.append({
                        'id': parts[0],
                        'name': parts[1].replace('_', ' ')
                    })
    return students


# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route('/')
def index():
    """Home page - Dashboard."""
    today = str(date.today())
    all_students = get_all_students()
    today_attendance = get_today_attendance()

    present_ids = {s['ID'] for s in today_attendance}
    attendance_status = []
    for student in all_students:
        attendance_status.append({
            'id': student['id'],
            'name': student['name'],
            'status': 'Present' if student['id'] in present_ids else 'Absent',
            'time': next(
                (s['Time'] for s in today_attendance if s['ID'] == student['id']),
                '—'
            )
        })

    total = len(all_students)
    present_count = len(today_attendance)
    percentage = round((present_count / total * 100), 1) if total > 0 else 0

    return render_template('index.html',
                          today=today,
                          attendance=attendance_status,
                          total=total,
                          present=present_count,
                          absent=total - present_count,
                          percentage=percentage,
                          now=datetime.now())


@app.route('/attendance')
def attendance_page():
    """Attendance history page."""
    records = []
    if os.path.exists(ATTENDANCE_RECORDS_DIR):
        files = sorted([f for f in os.listdir(ATTENDANCE_RECORDS_DIR)
                       if f.startswith('attendance_') and f.endswith('.csv')],
                      reverse=True)

        for file in files[:30]:  # Show last 30 days
            file_path = os.path.join(ATTENDANCE_RECORDS_DIR, file)
            date_str = file.replace('attendance_', '').replace('.csv', '')
            try:
                with open(file_path, 'r') as f:
                    reader = csv.DictReader(f)
                    daily_records = list(reader)
                    records.append({
                        'date': date_str,
                        'count': len(daily_records),
                        'records': daily_records
                    })
            except Exception:
                pass

    return render_template('attendance.html', records=records)


@app.route('/api/attendance/today')
def api_today():
    """API endpoint for today's attendance (JSON)."""
    today_attendance = get_today_attendance()
    all_students = get_all_students()
    return jsonify({
        'date': str(date.today()),
        'total': len(all_students),
        'present': len(today_attendance),
        'attendance': today_attendance
    })


@app.route('/download/<filename>')
def download_report(filename):
    """Download a report file."""
    file_path = os.path.join(ATTENDANCE_RECORDS_DIR, filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return "File not found", 404


# ─────────────────────────────────────────────
# RUN THE APP
# ─────────────────────────────────────────────

if __name__ == '__main__':
    print("=" * 55)
    print("  WEB DASHBOARD")
    print("  KKR GenAI Innovations")
    print("  https://kkrgenaiinnovations.com/")
    print("=" * 55)
    print("\n🌐 Starting web server...")
    print("   Open browser: http://localhost:5000")
    print("   Press Ctrl+C to stop\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
