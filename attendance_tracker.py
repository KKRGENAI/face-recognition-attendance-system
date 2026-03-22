"""
============================================================
Attendance Tracker Module
Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

PURPOSE:
    Core module that handles:
    - Loading registered face encodings
    - Recognizing faces from webcam
    - Marking attendance in database and CSV

HOW IT WORKS:
    1. Loads all face images from known_faces/ folder
    2. Creates mathematical "encodings" (128 numbers) for each face
    3. When a new face appears, compares its encoding with stored ones
    4. If match found, marks attendance for that person
"""

import face_recognition
import cv2
import numpy as np
import os
import csv
from datetime import datetime, date
import sqlite3
from config import (
    KNOWN_FACES_DIR, ATTENDANCE_RECORDS_DIR,
    DATABASE_PATH, CONFIDENCE_THRESHOLD,
    DUPLICATE_PREVENTION_MINUTES, CAMERA_INDEX,
    COLOR_KNOWN, COLOR_UNKNOWN, COLOR_TEXT,
    FONT_SCALE, FONT_THICKNESS, FACE_DETECTION_MODEL
)


# ─────────────────────────────────────────────
# FACE LOADING FUNCTIONS
# ─────────────────────────────────────────────

def load_known_faces():
    """
    Load all registered faces from the known_faces/ folder.

    Returns:
        known_encodings: List of face encodings (mathematical representations)
        known_names: List of names corresponding to each encoding
        known_ids: List of IDs corresponding to each encoding
    """
    known_encodings = []
    known_names = []
    known_ids = []

    print("\n📂 Loading registered faces...")

    # Check if folder exists and has data
    if not os.path.exists(KNOWN_FACES_DIR):
        print("❌ known_faces/ folder not found!")
        print("   Please run: python register_face.py")
        return [], [], []

    person_folders = os.listdir(KNOWN_FACES_DIR)

    if not person_folders:
        print("❌ No faces registered yet!")
        print("   Please run: python register_face.py first")
        return [], [], []

    # Loop through each person's folder
    for folder_name in person_folders:
        folder_path = os.path.join(KNOWN_FACES_DIR, folder_name)

        if not os.path.isdir(folder_path):
            continue

        # Extract ID and name from folder name (format: ID_Name)
        parts = folder_name.split('_', 1)
        if len(parts) < 2:
            person_id = folder_name
            person_name = folder_name
        else:
            person_id = parts[0]
            person_name = parts[1].replace('_', ' ')

        # Load each image in the person's folder
        image_files = [f for f in os.listdir(folder_path)
                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

        person_encodings = []

        for image_file in image_files:
            image_path = os.path.join(folder_path, image_file)

            try:
                # Load and encode the face image
                image = face_recognition.load_image_file(image_path)
                encodings = face_recognition.face_encodings(image)

                if encodings:
                    person_encodings.append(encodings[0])
            except Exception as e:
                pass  # Skip problematic images

        if person_encodings:
            # Average all encodings for this person for better accuracy
            avg_encoding = np.mean(person_encodings, axis=0)
            known_encodings.append(avg_encoding)
            known_names.append(person_name)
            known_ids.append(person_id)
            print(f"   ✅ Loaded: {person_name} (ID: {person_id}) "
                  f"- {len(person_encodings)} photos")

    print(f"\n📊 Total registered persons: {len(known_names)}\n")
    return known_encodings, known_names, known_ids


# ─────────────────────────────────────────────
# ATTENDANCE FUNCTIONS
# ─────────────────────────────────────────────

class AttendanceManager:
    """
    Manages attendance recording.
    Prevents duplicate entries and saves to CSV + Database.
    """

    def __init__(self):
        self.marked_today = {}  # Tracks who was marked today: {name: time}
        self.today = date.today()
        self.csv_file = self._get_csv_filename()
        self._init_csv()

    def _get_csv_filename(self):
        """Get today's attendance CSV filename."""
        os.makedirs(ATTENDANCE_RECORDS_DIR, exist_ok=True)
        filename = f"attendance_{self.today}.csv"
        return os.path.join(ATTENDANCE_RECORDS_DIR, filename)

    def _init_csv(self):
        """Create CSV file with headers if it doesn't exist."""
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Name", "Date", "Time", "Status"])
            print(f"📄 Created attendance file: {self.csv_file}")

    def mark_attendance(self, person_id, name):
        """
        Mark attendance for a person if not already marked.

        Args:
            person_id: The person's ID
            name: The person's name

        Returns:
            True if marked, False if already marked
        """
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%Y-%m-%d")

        # Check if already marked (prevent duplicates)
        if name in self.marked_today:
            last_marked = self.marked_today[name]
            time_diff = (now - last_marked).seconds / 60
            if time_diff < DUPLICATE_PREVENTION_MINUTES:
                return False  # Already marked within time window

        # Mark attendance
        self.marked_today[name] = now

        # Save to CSV
        with open(self.csv_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([person_id, name, current_date, current_time, "Present"])

        # Save to Database
        self._save_to_database(person_id, name, current_date, current_time)

        print(f"✅ Attendance marked: {name} (ID: {person_id}) at {current_time}")
        return True

    def _save_to_database(self, person_id, name, date_str, time_str):
        """Save attendance record to SQLite database."""
        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO attendance (student_id, name, date, time, status)
                VALUES (?, ?, ?, ?, 'Present')
            """, (person_id, name, date_str, time_str))
            conn.commit()
            conn.close()
        except Exception as e:
            pass  # Database might not be set up, CSV is backup

    def get_marked_count(self):
        """Return how many people have been marked today."""
        return len(self.marked_today)

    def is_marked(self, name):
        """Check if a person is already marked."""
        return name in self.marked_today


# ─────────────────────────────────────────────
# RECOGNITION FUNCTIONS
# ─────────────────────────────────────────────

def recognize_faces_in_frame(frame, known_encodings, known_names, known_ids):
    """
    Detect and recognize all faces in a single video frame.

    Args:
        frame: Video frame from webcam
        known_encodings: List of registered face encodings
        known_names: Corresponding names
        known_ids: Corresponding IDs

    Returns:
        List of (name, id, location, match_confidence) for each face found
    """
    results = []

    # Resize frame for faster processing (1/4 size)
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

    # Convert BGR (OpenCV format) to RGB (face_recognition format)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # Find all face locations in the frame
    face_locations = face_recognition.face_locations(
        rgb_small_frame,
        model=FACE_DETECTION_MODEL
    )

    # Get face encodings for all detected faces
    face_encodings = face_recognition.face_encodings(
        rgb_small_frame,
        face_locations
    )

    # Match each face with known faces
    for face_encoding, face_location in zip(face_encodings, face_locations):

        # Calculate distance to all known faces
        if known_encodings:
            face_distances = face_recognition.face_distance(
                known_encodings, face_encoding
            )
            best_match_index = np.argmin(face_distances)
            best_distance = face_distances[best_match_index]

            # Check if the match is good enough
            if best_distance <= CONFIDENCE_THRESHOLD:
                name = known_names[best_match_index]
                person_id = known_ids[best_match_index]
                confidence = round((1 - best_distance) * 100, 1)
            else:
                name = "Unknown"
                person_id = "???"
                confidence = 0
        else:
            name = "Unknown"
            person_id = "???"
            confidence = 0

        # Scale face location back to original frame size
        top, right, bottom, left = [coord * 4 for coord in face_location]
        location = (top, right, bottom, left)

        results.append((name, person_id, location, confidence))

    return results


def draw_results_on_frame(frame, recognition_results, attendance_manager):
    """
    Draw bounding boxes and labels on the video frame.
    Green box = Known person, Red box = Unknown person
    """
    for name, person_id, location, confidence in recognition_results:
        top, right, bottom, left = location

        # Choose color based on recognition
        if name != "Unknown":
            color = COLOR_KNOWN   # Green
            already_marked = attendance_manager.is_marked(name)
            mark_indicator = "✓" if already_marked else "→"
        else:
            color = COLOR_UNKNOWN  # Red
            mark_indicator = "?"

        # Draw rectangle around face
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

        # Draw label background
        cv2.rectangle(frame, (left, bottom - 35), (right, bottom),
                     color, cv2.FILLED)

        # Draw name text
        label = f"{mark_indicator} {name}"
        if confidence > 0:
            label += f" ({confidence}%)"

        cv2.putText(frame, label, (left + 6, bottom - 6),
                   cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)

        # Draw ID above the box
        if name != "Unknown":
            cv2.putText(frame, f"ID: {person_id}", (left, top - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    return frame


def add_info_overlay(frame, attendance_manager, total_registered):
    """Add information overlay to the frame."""
    # Top left info panel
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (300, 80), (0, 0, 0), -1)
    frame = cv2.addWeighted(overlay, 0.4, frame, 0.6, 0)

    now = datetime.now()
    cv2.putText(frame, f"Date: {now.strftime('%Y-%m-%d')}",
               (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_TEXT, 1)
    cv2.putText(frame, f"Time: {now.strftime('%H:%M:%S')}",
               (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_TEXT, 1)
    cv2.putText(frame,
               f"Present: {attendance_manager.get_marked_count()}/{total_registered}",
               (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    # Bottom instruction
    cv2.putText(frame, "Press 'Q' to quit | 'S' to save screenshot",
               (10, frame.shape[0] - 10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

    return frame
