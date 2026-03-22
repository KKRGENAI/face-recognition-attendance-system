"""
============================================================
MAIN PROGRAM - Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

HOW TO RUN:
    python main.py

CONTROLS:
    Q = Quit the system
    S = Save a screenshot

WHAT THIS DOES:
    1. Loads all registered faces
    2. Opens the webcam
    3. Continuously detects and recognizes faces
    4. Marks attendance automatically
    5. Saves attendance to CSV and database
"""

import cv2
import os
import sys
import time
from datetime import datetime
from colorama import init, Fore, Style

# Import our custom modules
from attendance_tracker import (
    load_known_faces,
    AttendanceManager,
    recognize_faces_in_frame,
    draw_results_on_frame,
    add_info_overlay
)
from config import CAMERA_INDEX, CAMERA_WIDTH, CAMERA_HEIGHT

# Initialize colorama for colored terminal output
init()


# ─────────────────────────────────────────────
# STARTUP BANNER
# ─────────────────────────────────────────────

def print_banner():
    """Print startup banner."""
    banner = f"""
{Fore.CYAN}{'=' * 62}
   ███████╗ █████╗  ██████╗███████╗    ██████╗ ███████╗ ██████╗
   ██╔════╝██╔══██╗██╔════╝██╔════╝    ██╔══██╗██╔════╝██╔════╝
   █████╗  ███████║██║     █████╗      ██████╔╝█████╗  ██║
   ██╔══╝  ██╔══██║██║     ██╔══╝      ██╔══██╗██╔══╝  ██║
   ██║     ██║  ██║╚██████╗███████╗    ██║  ██║███████╗╚██████╗
   ╚═╝     ╚═╝  ╚═╝ ╚═════╝╚══════╝   ╚═╝  ╚═╝╚══════╝ ╚═════╝
{'=' * 62}
   ATTENDANCE SYSTEM | Powered by AI & Computer Vision
   KKR GenAI Innovations
   https://kkrgenaiinnovations.com/
{'=' * 62}{Style.RESET_ALL}
"""
    print(banner)


# ─────────────────────────────────────────────
# MAIN FUNCTION
# ─────────────────────────────────────────────

def main():
    """Main function to run the attendance system."""
    print_banner()

    print(f"{Fore.YELLOW}🚀 Starting Face Recognition Attendance System...{Style.RESET_ALL}\n")

    # ── STEP 1: Load registered faces ──────────────────────────────
    print(f"{Fore.BLUE}📂 STEP 1: Loading registered faces...{Style.RESET_ALL}")
    known_encodings, known_names, known_ids = load_known_faces()

    if not known_encodings:
        print(f"\n{Fore.RED}❌ No faces found! Please register faces first.{Style.RESET_ALL}")
        print(f"   Run: {Fore.GREEN}python register_face.py{Style.RESET_ALL}")
        sys.exit(1)

    total_registered = len(known_names)
    print(f"{Fore.GREEN}✅ Loaded {total_registered} registered person(s){Style.RESET_ALL}")

    # ── STEP 2: Initialize attendance manager ───────────────────────
    print(f"\n{Fore.BLUE}📋 STEP 2: Setting up attendance manager...{Style.RESET_ALL}")
    attendance = AttendanceManager()
    print(f"{Fore.GREEN}✅ Attendance system initialized{Style.RESET_ALL}")
    print(f"   📄 Saving to: {attendance.csv_file}")

    # ── STEP 3: Open camera ─────────────────────────────────────────
    print(f"\n{Fore.BLUE}📷 STEP 3: Opening camera (index: {CAMERA_INDEX})...{Style.RESET_ALL}")
    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():
        print(f"\n{Fore.RED}❌ ERROR: Cannot open camera!{Style.RESET_ALL}")
        print("   Possible solutions:")
        print("   1. Check if webcam is connected")
        print("   2. Close other apps using the camera")
        print("   3. Try changing CAMERA_INDEX in config.py")
        sys.exit(1)

    # Set camera resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)

    print(f"{Fore.GREEN}✅ Camera opened successfully!{Style.RESET_ALL}")
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print("   ATTENDANCE SYSTEM IS RUNNING!")
    print("   Controls: Q = Quit | S = Screenshot")
    print(f"{'=' * 50}{Style.RESET_ALL}\n")

    # ── STEP 4: Main recognition loop ──────────────────────────────
    frame_count = 0
    process_every_n_frames = 3  # Process every 3rd frame for speed

    while True:
        ret, frame = cap.read()

        if not ret:
            print(f"\n{Fore.RED}❌ Error reading camera frame!{Style.RESET_ALL}")
            break

        # Flip for mirror effect
        frame = cv2.flip(frame, 1)
        frame_count += 1

        # Process every few frames for performance
        if frame_count % process_every_n_frames == 0:
            # Recognize faces
            recognition_results = recognize_faces_in_frame(
                frame, known_encodings, known_names, known_ids
            )

            # Mark attendance for recognized faces
            for name, person_id, location, confidence in recognition_results:
                if name != "Unknown" and confidence > 0:
                    was_marked = attendance.mark_attendance(person_id, name)

            # Draw results on frame
            frame = draw_results_on_frame(frame, recognition_results, attendance)

        # Add information overlay
        frame = add_info_overlay(frame, attendance, total_registered)

        # Show the frame
        cv2.imshow("Face Recognition Attendance System - KKR GenAI", frame)

        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == ord('Q'):
            print(f"\n{Fore.YELLOW}⚠️  Quitting...{Style.RESET_ALL}")
            break

        elif key == ord('s') or key == ord('S'):
            # Save screenshot
            screenshot_name = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(screenshot_name, frame)
            print(f"{Fore.GREEN}📸 Screenshot saved: {screenshot_name}{Style.RESET_ALL}")

    # ── STEP 5: Cleanup and summary ─────────────────────────────────
    cap.release()
    cv2.destroyAllWindows()

    print(f"\n{Fore.CYAN}{'=' * 50}")
    print("   SESSION SUMMARY")
    print(f"{'=' * 50}{Style.RESET_ALL}")
    print(f"   📊 Total registered: {total_registered}")
    print(f"   ✅ Attendance marked: {attendance.get_marked_count()}")
    print(f"   📄 Report saved: {attendance.csv_file}")
    print(f"\n{Fore.GREEN}✅ Session ended successfully!{Style.RESET_ALL}")
    print(f"\n   Run {Fore.CYAN}python report_generator.py{Style.RESET_ALL} to generate full report")


# ─────────────────────────────────────────────
# RUN THE PROGRAM
# ─────────────────────────────────────────────

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}⚠️  System stopped by user.{Style.RESET_ALL}")
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"\n{Fore.RED}❌ Unexpected error: {e}{Style.RESET_ALL}")
        print(f"   Check {Fore.CYAN}docs/troubleshooting.md{Style.RESET_ALL} for help")
        cv2.destroyAllWindows()
