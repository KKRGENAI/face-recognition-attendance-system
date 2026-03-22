"""
============================================================
Face Recognition Attendance System - Configuration File
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

This file contains all settings you can customize.
Edit values here to change how the system behaves.
"""

import os

# ─────────────────────────────────────────────
# CAMERA SETTINGS
# ─────────────────────────────────────────────

# Camera index: 0 = default/built-in webcam, 1 = external camera
CAMERA_INDEX = 0

# Camera resolution
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# ─────────────────────────────────────────────
# FACE RECOGNITION SETTINGS
# ─────────────────────────────────────────────

# Confidence threshold for face matching
# Lower value = more strict matching (fewer false positives)
# Higher value = more lenient matching (may allow wrong matches)
# Recommended: 0.5 to 0.65
CONFIDENCE_THRESHOLD = 0.55

# Number of photos to capture when registering a new face
# More photos = better accuracy
REGISTRATION_PHOTOS = 30

# Face detection model: "hog" (faster) or "cnn" (more accurate, needs GPU)
FACE_DETECTION_MODEL = "hog"

# ─────────────────────────────────────────────
# ATTENDANCE SETTINGS
# ─────────────────────────────────────────────

# Minimum time (in minutes) between attendance marks for same person
# Prevents duplicate entries
DUPLICATE_PREVENTION_MINUTES = 60

# Attendance start time (for late marking)
ATTENDANCE_START_TIME = "08:00"
ATTENDANCE_END_TIME = "18:00"

# ─────────────────────────────────────────────
# FILE PATHS
# ─────────────────────────────────────────────

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Folder to store registered face images
KNOWN_FACES_DIR = os.path.join(BASE_DIR, "known_faces")

# Folder to save attendance CSV files
ATTENDANCE_RECORDS_DIR = os.path.join(BASE_DIR, "attendance_records")

# Database file path
DATABASE_PATH = os.path.join(BASE_DIR, "database", "attendance.db")

# ─────────────────────────────────────────────
# WEB DASHBOARD SETTINGS
# ─────────────────────────────────────────────

# Flask server settings
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
FLASK_DEBUG = True

# Secret key for Flask sessions (change this in production!)
SECRET_KEY = "kkrgenai-face-recognition-2024"

# ─────────────────────────────────────────────
# DISPLAY SETTINGS
# ─────────────────────────────────────────────

# Colors for bounding boxes (BGR format for OpenCV)
COLOR_KNOWN = (0, 255, 0)       # Green for recognized faces
COLOR_UNKNOWN = (0, 0, 255)     # Red for unknown faces
COLOR_TEXT = (255, 255, 255)    # White for text

# Font size for name display on camera
FONT_SCALE = 0.8
FONT_THICKNESS = 2

# ─────────────────────────────────────────────
# ORGANIZATION INFO
# ─────────────────────────────────────────────

ORG_NAME = "KKR GenAI Innovations"
ORG_WEBSITE = "https://kkrgenaiinnovations.com/"
ORG_WHATSAPP = "+1 470-861-6312"
