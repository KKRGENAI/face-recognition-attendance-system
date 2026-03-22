# 🎓 Face Recognition Attendance System

<div align="center">

![Face Recognition Banner](https://img.shields.io/badge/AI-Face%20Recognition-blue?style=for-the-badge&logo=opencv)
![Python](https://img.shields.io/badge/Python-3.8%2B-green?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-red?style=for-the-badge&logo=opencv)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**An AI-Powered Smart Attendance System using Face Recognition Technology**

*Developed under the guidance of [KKR GenAI Innovations](https://kkrgenaiinnovations.com/)*

</div>

---

## 📋 Table of Contents

1. [About the Project](#-about-the-project)
2. [How It Works](#-how-it-works)
3. [Features](#-features)
4. [Applications](#-applications)
5. [Project Structure](#-project-structure)
6. [Prerequisites](#-prerequisites)
7. [Step-by-Step Setup Guide](#-step-by-step-setup-guide)
8. [How to Run](#-how-to-run)
9. [Usage Instructions](#-usage-instructions)
10. [Troubleshooting](#-troubleshooting)
11. [About KKR GenAI Innovations](#-about-kkr-genai-innovations)
12. [Contact & Support](#-contact--support)

---

## 🚀 About the Project

The **Face Recognition Attendance System** is an advanced AI-powered application that automatically identifies individuals using their facial features and marks their attendance — without any manual intervention.

> **No more proxy attendance! No more register signing! Just look at the camera and you're marked present.**

### What makes this special?
- Uses **Deep Learning** and **Computer Vision** to identify faces
- Stores attendance records in a **database** automatically
- Generates **daily/monthly reports** in Excel format
- Works in **real-time** using your webcam
- Simple and easy to understand for students

---

## 🧠 How It Works

```
Step 1: Register Face         Step 2: Recognition           Step 3: Mark Attendance
┌─────────────────┐          ┌─────────────────┐           ┌─────────────────┐
│  Capture 30-50  │          │  Open Webcam    │           │ Save Name +     │
│  photos of a   │  ──────► │  Detect Face    │  ──────►  │ Time + Date     │
│  person's face  │          │  Match with DB  │           │ to Database     │
└─────────────────┘          └─────────────────┘           └─────────────────┘
```

### The Technology Behind It:

| Technology | Purpose |
|------------|---------|
| **OpenCV** | Captures video from webcam, detects faces |
| **face_recognition library** | Identifies who the face belongs to |
| **NumPy** | Processes image data (numbers) |
| **SQLite / CSV** | Stores attendance records |
| **Flask (optional)** | Provides web-based dashboard |
| **Pandas** | Generates attendance reports |

---

## ✨ Features

- ✅ **Real-time face detection** from webcam
- ✅ **Automatic attendance marking** — no manual input needed
- ✅ **Multiple face recognition** simultaneously
- ✅ **Prevents duplicate entries** for same day
- ✅ **Attendance reports** in CSV/Excel format
- ✅ **Easy face registration** for new students/employees
- ✅ **Unknown face detection** — alerts for unregistered people
- ✅ **Date and time stamping** for each attendance entry
- ✅ **Simple web dashboard** to view records
- ✅ **Works on Windows, Mac, Linux**

---

## 🏫 Applications

This system can be used in:

| Place | Use Case |
|-------|----------|
| 🏫 **Schools** | Mark student attendance in classrooms |
| 🎓 **Colleges** | Track attendance for each subject/period |
| 🏢 **Offices** | Employee check-in and check-out tracking |
| 🏥 **Hospitals** | Staff attendance management |
| 🏭 **Factories** | Worker shift attendance |
| 🎪 **Events** | Participant entry management |

---

## 📁 Project Structure

```
face-recognition-attendance-system/
│
├── 📄 README.md                    ← You are here! (Documentation)
├── 📄 requirements.txt             ← Python packages needed
├── 📄 .gitignore                   ← Files to ignore in git
│
├── 🐍 main.py                      ← Main program (Run this!)
├── 🐍 register_face.py             ← Register new people
├── 🐍 attendance_tracker.py        ← Core recognition logic
├── 🐍 report_generator.py          ← Generate attendance reports
│
├── 📁 known_faces/                 ← Store registered face images
│   └── (face images go here)
│
├── 📁 attendance_records/          ← Attendance CSV files stored here
│   └── attendance_YYYY-MM-DD.csv
│
├── 📁 database/                    ← Database files
│   ├── setup_database.py           ← Creates the database
│   └── attendance.db               ← SQLite database (auto-created)
│
├── 📁 templates/                   ← Web interface HTML files
│   ├── index.html
│   ├── register.html
│   └── attendance.html
│
├── 📁 static/                      ← Web styling files
│   ├── css/style.css
│   └── js/main.js
│
└── 📁 docs/                        ← Extra documentation
    ├── setup_guide.md
    └── troubleshooting.md
```

---

## 📦 Prerequisites

Before you begin, make sure you have these installed:

### Required Software:
1. **Python 3.8 or higher** — [Download here](https://www.python.org/downloads/)
2. **pip** (comes with Python)
3. **Git** — [Download here](https://git-scm.com/downloads)
4. **Webcam** (built-in or external)
5. **Visual Studio Build Tools** (Windows only) — for compiling dlib

### Check if Python is installed:
```bash
python --version
# Should show: Python 3.8.x or higher
```

---

## 🛠️ Step-by-Step Setup Guide

> Follow each step carefully. Don't skip any step!

---

### STEP 1: Clone the Repository

Open **Command Prompt** (Windows) or **Terminal** (Mac/Linux):

```bash
# Clone the project
git clone https://github.com/kkrgenaiinnovations/face-recognition-attendance-system.git

# Go into the project folder
cd face-recognition-attendance-system
```

---

### STEP 2: Create a Virtual Environment

A virtual environment keeps your project packages separate from other Python projects.

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

> **How to know it's activated?** You'll see `(venv)` at the start of your command line.

---

### STEP 3: Install Required Packages

```bash
# Install all required packages at once
pip install -r requirements.txt
```

> ⏳ This will take 5-10 minutes. Please wait patiently!

**What gets installed:**
- `opencv-python` — for camera and image processing
- `face-recognition` — for identifying faces
- `dlib` — the AI engine behind face recognition
- `numpy` — for mathematical calculations on images
- `pandas` — for creating attendance reports
- `flask` — for the web dashboard
- `openpyxl` — for Excel report generation

---

### STEP 4: Set Up the Database

```bash
# Run database setup
python database/setup_database.py
```

You should see:
```
✅ Database created successfully!
✅ Tables created: students, attendance
```

---

### STEP 5: Register Faces

Now you need to register the faces of people whose attendance you want to track.

```bash
# Run the face registration script
python register_face.py
```

**Follow the on-screen instructions:**
1. Enter the person's name when asked
2. Enter their ID (roll number / employee ID)
3. Look at the camera
4. The system will capture 30 photos automatically
5. Press `q` to quit after registration

```
Enter student name: John Doe
Enter student ID: STU001
📸 Capturing face images... Look at the camera!
[====================] 30/30 photos captured
✅ John Doe registered successfully!
```

> **Tip:** Register in good lighting for better accuracy!

---

### STEP 6: Run the Attendance System

```bash
# Start the attendance system
python main.py
```

The webcam will open and start recognizing faces automatically!

```
🚀 Face Recognition Attendance System Started
📷 Camera opened successfully
⏳ Processing...
✅ John Doe - Attendance Marked at 09:15:32
✅ Jane Smith - Attendance Marked at 09:16:01
❓ Unknown Person Detected
```

**Press `q` to stop the system.**

---

### STEP 7: Generate Attendance Reports

```bash
# Generate today's report
python report_generator.py

# Generate report for specific date
python report_generator.py --date 2024-01-15

# Generate monthly report
python report_generator.py --month 2024-01
```

Reports are saved in `attendance_records/` folder as CSV files.

---

### STEP 8: View Web Dashboard (Optional)

```bash
# Start the web dashboard
python app.py
```

Open your browser and go to: **http://localhost:5000**

You'll see a beautiful dashboard with:
- Today's attendance
- Attendance percentage
- Student list
- Download reports

---

## 💻 How to Run (Quick Reference)

```bash
# 1. Activate virtual environment
venv\Scripts\activate          # Windows
source venv/bin/activate        # Mac/Linux

# 2. Register a new face
python register_face.py

# 3. Start attendance system
python main.py

# 4. Generate report
python report_generator.py

# 5. Start web dashboard
python app.py
```

---

## 📖 Usage Instructions

### Registering Multiple Students

You can register multiple students one by one:

```bash
python register_face.py
# Follow prompts for each student
# Repeat for all students
```

### Attendance Report Format

The CSV report looks like this:

| ID | Name | Date | Time | Status |
|----|------|------|------|--------|
| STU001 | John Doe | 2024-01-15 | 09:15:32 | Present |
| STU002 | Jane Smith | 2024-01-15 | 09:16:01 | Present |
| STU003 | Bob Wilson | 2024-01-15 | — | Absent |

### Understanding the Camera Display

When `main.py` runs, the camera window shows:
- 🟩 **Green box** = Recognized face (shows name)
- 🟥 **Red box** = Unknown face
- Text shows name and time of detection

---

## ❗ Troubleshooting

### Problem 1: Camera not opening
```
Error: Cannot open camera
```
**Solution:**
- Check if your webcam is connected
- Close other apps using the camera (Zoom, Teams, etc.)
- Try changing camera index: `cv2.VideoCapture(1)` instead of `0`

---

### Problem 2: dlib installation fails
```
Error: Failed building wheel for dlib
```
**Solution for Windows:**
```bash
pip install cmake
pip install dlib
```
Or download pre-built wheel from [here](https://github.com/jloh02/dlib/releases)

---

### Problem 3: Face not recognized
**Possible reasons:**
- Poor lighting — use a bright room
- Face too far from camera — come closer
- Blurry images during registration — retake photos

**Solution:** Re-register the face in good lighting conditions

---

### Problem 4: ModuleNotFoundError
```
ModuleNotFoundError: No module named 'cv2'
```
**Solution:**
```bash
pip install opencv-python
```

---

### Problem 5: Low accuracy
**Solution:**
- Register more photos (increase to 50-100)
- Ensure consistent lighting
- Register from different angles

---

## 🔧 Configuration

You can customize settings in `config.py`:

```python
# Confidence threshold (lower = stricter matching)
CONFIDENCE_THRESHOLD = 0.6

# Number of photos to capture during registration
REGISTRATION_PHOTOS = 30

# Camera index (0 = default webcam, 1 = external camera)
CAMERA_INDEX = 0

# Attendance session time (prevent duplicate in minutes)
SESSION_TIME = 60
```

---

## 📊 System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Windows 10 / Ubuntu 18 | Windows 11 / Ubuntu 22 |
| Python | 3.8 | 3.10+ |
| RAM | 4 GB | 8 GB |
| Storage | 2 GB free | 5 GB free |
| Camera | 720p | 1080p |
| Processor | Intel i3 | Intel i5/i7 |

---

## 🎯 Learning Outcomes

After completing this project, students will understand:

- ✅ How **Computer Vision** works
- ✅ Basics of **Machine Learning** and **Deep Learning**
- ✅ How to use **OpenCV** for image processing
- ✅ Working with **databases** (SQLite)
- ✅ Building **Python applications**
- ✅ Creating **web interfaces** with Flask
- ✅ Generating **data reports** with Pandas
- ✅ **Real-world AI application** development

---

## 🏆 About KKR GenAI Innovations

<div align="center">

**KKR GenAI Innovations** is a leading global IT solutions provider committed to revolutionizing the way businesses and students engage with AI technology.

🌐 **Website:** [https://kkrgenaiinnovations.com/](https://kkrgenaiinnovations.com/)

</div>

### Our Mission
> *"To future-proof businesses and students by delivering AI-powered solutions, cutting-edge digital technologies, and training programs that prepare professionals and young learners for the opportunities of tomorrow."*

### Our Services
- 🤖 **AI Solutions** — Implementing intelligent systems
- 📊 **Data Analytics** — Extracting actionable insights
- 💻 **Software Development** — Custom business solutions
- 🌐 **App & Web Development** — Scalable digital platforms
- ☁️ **Cloud Management** — Secure infrastructure solutions
- 🎓 **AI Training** — Programs for IT & non-IT professionals, and children

### Why Learn with KKR GenAI?
- ✅ Industry-relevant curriculum
- ✅ Hands-on project-based learning
- ✅ Expert mentors with real-world experience
- ✅ Placement support
- ✅ Certification programs

---

## 📞 Contact & Support

<div align="center">

### 🌐 Connect with KKR GenAI Innovations

| Platform | Link |
|----------|------|
| 🌐 **Website** | [kkrgenaiinnovations.com](https://kkrgenaiinnovations.com/) |
| 🐦 **Twitter / X** | [@kkr_genai_](https://x.com/kkr_genai_) |
| 📘 **Facebook** | [KKR GenAI Innovations](https://www.facebook.com/kkrgenaiinnovations) |
| 📸 **Instagram** | [@kkrgenaiinnovations](https://www.instagram.com/kkrgenaiinnovations/) |
| 💼 **LinkedIn** | [KKR GenAI Innovations](https://www.linkedin.com/company/kkr-genai-innovations/about/) |
| 💬 **WhatsApp** | [+1 470-861-6312](https://wa.me/14708616312) |

</div>

---

## 📜 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute for educational purposes.

---

<div align="center">

**Made with ❤️ by KKR GenAI Innovations**

*Empowering students with real-world AI skills*

⭐ **Star this repo if you found it helpful!** ⭐

</div>
