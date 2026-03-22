# 📖 Complete Setup Guide
## Face Recognition Attendance System
### KKR GenAI Innovations | https://kkrgenaiinnovations.com/

---

## What You Will Need

| Requirement | Details |
|-------------|---------|
| Computer | Windows 10/11, Mac, or Linux |
| RAM | At least 4 GB (8 GB recommended) |
| Webcam | Built-in laptop camera or USB webcam |
| Python | Version 3.8 or higher |
| Internet | For downloading packages (one-time) |

---

## Part 1: Installing Python

### Windows:
1. Go to https://python.org/downloads/
2. Click "Download Python 3.11.x" (latest version)
3. Run the installer
4. **IMPORTANT:** Check the box "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

**Verify installation:**
Open Command Prompt (search "cmd" in start menu):
```
python --version
```
Should show: `Python 3.11.x`

### Mac:
```bash
brew install python3
```
Or download from https://python.org

### Ubuntu/Linux:
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

---

## Part 2: Installing Git

Git is needed to download this project.

### Windows:
1. Go to https://git-scm.com/downloads
2. Download and install Git for Windows
3. Use default settings during installation

### Mac:
```bash
xcode-select --install
```

### Linux:
```bash
sudo apt install git
```

**Verify:**
```
git --version
```

---

## Part 3: Project Setup (Step by Step)

### Step 1 — Download the Project
```bash
git clone https://github.com/kkrgenaiinnovations/face-recognition-attendance-system.git
cd face-recognition-attendance-system
```

### Step 2 — Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

✅ You'll see `(venv)` in your command line — that means it's active!

### Step 3 — Install Packages

**For Windows (easiest way):**
```bash
pip install cmake
pip install dlib
pip install -r requirements.txt
```

**For Mac/Linux:**
```bash
pip install -r requirements.txt
```

Wait 5-10 minutes for installation to complete.

### Step 4 — Setup Database
```bash
python database/setup_database.py
```

Output should be:
```
✅ Database created successfully!
✅ Tables created: students, attendance
```

---

## Part 4: Using the System

### Register a Student/Employee
```bash
python register_face.py
```
- Enter name and ID when prompted
- Look at the camera
- The system captures 30 photos automatically

### Start Attendance System
```bash
python main.py
```
- Camera opens automatically
- Recognized faces are marked present
- Press `Q` to stop

### Generate Reports
```bash
python report_generator.py          # Today's report
python report_generator.py --date 2024-01-15   # Specific date
python report_generator.py --month 2024-01     # Monthly
```

### Web Dashboard
```bash
python app.py
```
Open browser: http://localhost:5000

---

## Part 5: Understanding the System

### How Face Recognition Works

```
Your Face (Image)
       ↓
   OpenCV detects face location
       ↓
   face_recognition converts to 128 numbers
   (This is the "face encoding")
       ↓
   Compare with stored encodings
       ↓
   Best match found → Person identified!
       ↓
   Attendance marked in CSV + Database
```

### File Structure Explained

```
known_faces/
└── STU001_John_Doe/
    ├── 1.jpg    ← Photo captured during registration
    ├── 2.jpg
    └── ...30.jpg

attendance_records/
└── attendance_2024-01-15.csv   ← Daily attendance file
```

---

## Contact KKR GenAI Innovations

| Platform | Link |
|----------|------|
| 🌐 Website | https://kkrgenaiinnovations.com/ |
| 💬 WhatsApp | +1 470-861-6312 |
| 🐦 Twitter | https://x.com/kkr_genai_ |
| 📘 Facebook | https://www.facebook.com/kkrgenaiinnovations |
| 📸 Instagram | https://www.instagram.com/kkrgenaiinnovations/ |
| 💼 LinkedIn | https://www.linkedin.com/company/kkr-genai-innovations/about/ |
