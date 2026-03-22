"""
============================================================
Face Registration Script
Face Recognition Attendance System
KKR GenAI Innovations | https://kkrgenaiinnovations.com/
============================================================

PURPOSE:
    Register new students/employees into the system by
    capturing their face photos from the webcam.

HOW TO RUN:
    python register_face.py

WHAT IT DOES:
    1. Asks for the person's name and ID
    2. Opens the webcam
    3. Captures 30 face photos automatically
    4. Saves photos to the known_faces/ folder
"""

import cv2
import os
import time
from config import (
    CAMERA_INDEX, KNOWN_FACES_DIR,
    REGISTRATION_PHOTOS, COLOR_KNOWN, COLOR_TEXT
)

# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────

def create_folder(name, student_id):
    """
    Create a folder for the person inside known_faces/
    Folder name format: ID_Name  (e.g., STU001_John_Doe)
    """
    folder_name = f"{student_id}_{name.replace(' ', '_')}"
    folder_path = os.path.join(KNOWN_FACES_DIR, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    return folder_path


def draw_face_box(frame, face_coords, label="Capturing..."):
    """
    Draw a green box around the detected face with a label.
    """
    (x, y, w, h) = face_coords
    cv2.rectangle(frame, (x, y), (x + w, y + h), COLOR_KNOWN, 2)
    cv2.putText(frame, label, (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_KNOWN, 2)
    return frame


def detect_face(frame, face_cascade):
    """
    Detect faces in a video frame.
    Returns list of face coordinates (x, y, w, h).
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(100, 100)
    )
    return faces


# ─────────────────────────────────────────────
# MAIN REGISTRATION FUNCTION
# ─────────────────────────────────────────────

def register_face():
    """
    Main function to register a new face.
    """
    print("=" * 60)
    print("  FACE RECOGNITION ATTENDANCE SYSTEM")
    print("  KKR GenAI Innovations")
    print("  https://kkrgenaiinnovations.com/")
    print("=" * 60)
    print("\n📝 FACE REGISTRATION MODULE\n")

    # Get user information
    name = input("Enter student/employee name: ").strip()
    if not name:
        print("❌ Name cannot be empty!")
        return

    student_id = input("Enter ID (Roll No / Employee ID): ").strip()
    if not student_id:
        print("❌ ID cannot be empty!")
        return

    print(f"\n👤 Registering: {name} (ID: {student_id})")

    # Create folder for this person
    save_folder = create_folder(name, student_id)
    print(f"📁 Photos will be saved to: {save_folder}")

    # Check if person already registered
    existing_photos = [f for f in os.listdir(save_folder)
                      if f.endswith(('.jpg', '.png'))]
    if existing_photos:
        overwrite = input(
            f"\n⚠️  {name} already has {len(existing_photos)} photos. "
            f"Add more? (y/n): "
        ).strip().lower()
        if overwrite != 'y':
            print("Registration cancelled.")
            return

    # Load face detection model
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    # Open camera
    print(f"\n📷 Opening camera (index: {CAMERA_INDEX})...")
    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():
        print("❌ Error: Could not open camera!")
        print("   Try: Check if camera is connected")
        print("   Try: Change CAMERA_INDEX in config.py")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print(f"\n✅ Camera opened successfully!")
    print(f"📸 Will capture {REGISTRATION_PHOTOS} photos")
    print("📌 Instructions:")
    print("   - Look directly at the camera")
    print("   - Slowly turn your head left and right")
    print("   - Make sure your face is well-lit")
    print("   - Press 'q' to quit anytime\n")

    # Count down before starting
    for i in range(3, 0, -1):
        print(f"Starting in {i}...")
        time.sleep(1)

    print("🚀 Capturing photos now...\n")

    photo_count = 0
    start_photo_count = len(existing_photos)
    total_target = REGISTRATION_PHOTOS

    while photo_count < total_target:
        ret, frame = cap.read()

        if not ret:
            print("❌ Error reading camera frame!")
            break

        # Flip frame for mirror effect
        frame = cv2.flip(frame, 1)

        # Detect faces
        faces = detect_face(frame, face_cascade)

        # Display progress bar on frame
        progress = int((photo_count / total_target) * 100)
        progress_bar = f"Progress: [{'=' * (progress // 5)}{' ' * (20 - progress // 5)}] {progress}%"
        cv2.putText(frame, progress_bar, (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_TEXT, 2)

        # Display name
        cv2.putText(frame, f"Registering: {name}", (10, 460),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_TEXT, 2)

        # If face detected, capture it
        if len(faces) > 0:
            # Use the largest face detected
            face = max(faces, key=lambda f: f[2] * f[3])
            (x, y, w, h) = face

            # Draw box around face
            label = f"Photo {photo_count + 1}/{total_target}"
            frame = draw_face_box(frame, face, label)

            # Save the face image
            photo_filename = f"{start_photo_count + photo_count + 1}.jpg"
            photo_path = os.path.join(save_folder, photo_filename)

            # Crop just the face with some padding
            padding = 30
            x1 = max(0, x - padding)
            y1 = max(0, y - padding)
            x2 = min(frame.shape[1], x + w + padding)
            y2 = min(frame.shape[0], y + h + padding)

            face_image = frame[y1:y2, x1:x2]
            cv2.imwrite(photo_path, face_image)
            photo_count += 1

            # Print progress
            print(f"   📸 Captured photo {photo_count}/{total_target}", end='\r')

            # Small delay between captures
            time.sleep(0.15)

        else:
            # No face detected
            cv2.putText(frame, "No face detected - Look at camera!",
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX,
                       0.6, (0, 0, 255), 2)

        # Show the camera window
        cv2.imshow(f"Registering {name} - Press Q to quit", frame)

        # Check for quit key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n\nRegistration cancelled by user.")
            break

    # Clean up
    cap.release()
    cv2.destroyAllWindows()

    # Summary
    print(f"\n\n{'=' * 50}")
    print(f"✅ Registration Complete!")
    print(f"   Name: {name}")
    print(f"   ID: {student_id}")
    print(f"   Photos captured: {photo_count}")
    print(f"   Saved to: {save_folder}")
    print(f"{'=' * 50}")
    print("\n✅ You can now run main.py to start the attendance system!")


# ─────────────────────────────────────────────
# RUN THE SCRIPT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    # Make sure known_faces folder exists
    os.makedirs(KNOWN_FACES_DIR, exist_ok=True)

    try:
        register_face()
    except KeyboardInterrupt:
        print("\n\n⚠️  Registration interrupted by user.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please check the troubleshooting guide in docs/troubleshooting.md")
