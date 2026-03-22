"""
============================================================
Attendance Report Generator
Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

HOW TO RUN:
    # Generate today's report
    python report_generator.py

    # Generate report for a specific date
    python report_generator.py --date 2024-01-15

    # Generate monthly report
    python report_generator.py --month 2024-01

    # Generate report for all dates
    python report_generator.py --all
"""

import os
import csv
import argparse
import sqlite3
import pandas as pd
from datetime import datetime, date
from config import ATTENDANCE_RECORDS_DIR, DATABASE_PATH, KNOWN_FACES_DIR


# ─────────────────────────────────────────────
# GET REGISTERED STUDENTS
# ─────────────────────────────────────────────

def get_all_registered_students():
    """
    Get list of all registered students from known_faces/ folder.
    Returns list of (id, name) tuples.
    """
    students = []

    if not os.path.exists(KNOWN_FACES_DIR):
        return students

    for folder_name in os.listdir(KNOWN_FACES_DIR):
        folder_path = os.path.join(KNOWN_FACES_DIR, folder_name)
        if os.path.isdir(folder_path):
            parts = folder_name.split('_', 1)
            if len(parts) >= 2:
                student_id = parts[0]
                student_name = parts[1].replace('_', ' ')
                students.append((student_id, student_name))

    return students


# ─────────────────────────────────────────────
# REPORT GENERATION FUNCTIONS
# ─────────────────────────────────────────────

def generate_daily_report(target_date=None):
    """
    Generate attendance report for a specific date.

    Args:
        target_date: Date string (YYYY-MM-DD) or None for today

    Returns:
        DataFrame with attendance data
    """
    if target_date is None:
        target_date = str(date.today())

    print(f"\n📊 Generating attendance report for: {target_date}")

    # Read the CSV file for this date
    csv_file = os.path.join(ATTENDANCE_RECORDS_DIR,
                           f"attendance_{target_date}.csv")

    # Get all registered students
    all_students = get_all_registered_students()

    if not all_students:
        print("❌ No students registered yet!")
        return None

    # Read present students from CSV
    present_students = {}
    if os.path.exists(csv_file):
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                present_students[row['ID']] = {
                    'name': row['Name'],
                    'time': row['Time'],
                    'status': row['Status']
                }
    else:
        print(f"   ⚠️  No attendance file found for {target_date}")
        print("   (Marking all students as absent)")

    # Build complete report with absent marking
    report_data = []
    for student_id, student_name in all_students:
        if student_id in present_students:
            report_data.append({
                'ID': student_id,
                'Name': student_name,
                'Date': target_date,
                'Time': present_students[student_id]['time'],
                'Status': '✅ Present'
            })
        else:
            report_data.append({
                'ID': student_id,
                'Name': student_name,
                'Date': target_date,
                'Time': '—',
                'Status': '❌ Absent'
            })

    df = pd.DataFrame(report_data)

    # Print report to terminal
    print(f"\n{'=' * 65}")
    print(f"  ATTENDANCE REPORT — {target_date}")
    print(f"{'=' * 65}")
    print(df.to_string(index=False))
    print(f"{'=' * 65}")
    print(f"  Total Students : {len(all_students)}")
    print(f"  Present        : {sum(1 for d in report_data if 'Present' in d['Status'])}")
    print(f"  Absent         : {sum(1 for d in report_data if 'Absent' in d['Status'])}")

    total = len(all_students)
    present_count = sum(1 for d in report_data if 'Present' in d['Status'])
    percentage = (present_count / total * 100) if total > 0 else 0
    print(f"  Percentage     : {percentage:.1f}%")
    print(f"{'=' * 65}")

    # Save Excel report
    excel_path = os.path.join(
        ATTENDANCE_RECORDS_DIR,
        f"report_{target_date}.xlsx"
    )
    os.makedirs(ATTENDANCE_RECORDS_DIR, exist_ok=True)

    try:
        df.to_excel(excel_path, index=False)
        print(f"\n📁 Excel report saved: {excel_path}")
    except Exception as e:
        print(f"\n⚠️  Could not save Excel (install openpyxl): {e}")
        # Save as CSV instead
        csv_path = excel_path.replace('.xlsx', '.csv')
        df.to_csv(csv_path, index=False)
        print(f"   Saved as CSV instead: {csv_path}")

    return df


def generate_monthly_report(month_str=None):
    """
    Generate combined attendance report for a full month.

    Args:
        month_str: Month string (YYYY-MM) or None for current month
    """
    if month_str is None:
        month_str = datetime.now().strftime("%Y-%m")

    print(f"\n📊 Generating monthly report for: {month_str}")

    # Find all CSV files for this month
    all_files = []
    if os.path.exists(ATTENDANCE_RECORDS_DIR):
        for f in os.listdir(ATTENDANCE_RECORDS_DIR):
            if f.startswith(f"attendance_{month_str}") and f.endswith('.csv'):
                all_files.append(os.path.join(ATTENDANCE_RECORDS_DIR, f))

    if not all_files:
        print(f"❌ No attendance records found for {month_str}")
        return None

    # Combine all daily records
    all_dfs = []
    for file in sorted(all_files):
        try:
            df = pd.read_csv(file)
            all_dfs.append(df)
        except Exception as e:
            pass

    if not all_dfs:
        print("❌ Could not read any attendance files!")
        return None

    combined_df = pd.concat(all_dfs, ignore_index=True)

    # Create pivot table (student vs date)
    all_students = get_all_registered_students()
    dates = sorted(combined_df['Date'].unique())

    pivot_data = {'Name': [name for _, name in all_students]}

    for d in dates:
        day_data = combined_df[combined_df['Date'] == d]
        present_ids = set(day_data['ID'].astype(str).values)
        pivot_data[d] = [
            'P' if sid in present_ids else 'A'
            for sid, _ in all_students
        ]

    # Add attendance percentage column
    pivot_df = pd.DataFrame(pivot_data)
    if dates:
        pivot_df['%'] = pivot_df.apply(
            lambda row: f"{(sum(1 for d in dates if row.get(d, 'A') == 'P') / len(dates) * 100):.0f}%",
            axis=1
        )

    print(f"\n{'=' * 80}")
    print(f"  MONTHLY ATTENDANCE REPORT — {month_str}")
    print(f"  P = Present | A = Absent")
    print(f"{'=' * 80}")
    print(pivot_df.to_string(index=False))
    print(f"{'=' * 80}")

    # Save monthly report
    monthly_excel = os.path.join(
        ATTENDANCE_RECORDS_DIR,
        f"monthly_report_{month_str}.xlsx"
    )
    try:
        pivot_df.to_excel(monthly_excel, index=False)
        print(f"\n📁 Monthly report saved: {monthly_excel}")
    except Exception as e:
        monthly_csv = monthly_excel.replace('.xlsx', '.csv')
        pivot_df.to_csv(monthly_csv, index=False)
        print(f"\n📁 Monthly report saved: {monthly_csv}")

    return pivot_df


# ─────────────────────────────────────────────
# COMMAND LINE INTERFACE
# ─────────────────────────────────────────────

def main():
    """Main function with command line argument support."""
    parser = argparse.ArgumentParser(
        description='Face Recognition Attendance Report Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python report_generator.py                      Generate today's report
  python report_generator.py --date 2024-01-15    Report for specific date
  python report_generator.py --month 2024-01      Monthly report
  python report_generator.py --all                All records summary
        """
    )
    parser.add_argument('--date', type=str, help='Date (YYYY-MM-DD)')
    parser.add_argument('--month', type=str, help='Month (YYYY-MM)')
    parser.add_argument('--all', action='store_true', help='All records')

    args = parser.parse_args()

    print("=" * 60)
    print("  ATTENDANCE REPORT GENERATOR")
    print("  KKR GenAI Innovations")
    print("  https://kkrgenaiinnovations.com/")
    print("=" * 60)

    if args.month:
        generate_monthly_report(args.month)
    elif args.all:
        generate_monthly_report()
    else:
        generate_daily_report(args.date)

    print(f"\n✅ Report generation complete!")
    print(f"📁 Check the '{ATTENDANCE_RECORDS_DIR}' folder for saved reports.\n")


if __name__ == "__main__":
    main()
