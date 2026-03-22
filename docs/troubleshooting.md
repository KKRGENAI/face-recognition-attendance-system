# 🔧 Troubleshooting Guide
## Face Recognition Attendance System
### KKR GenAI Innovations | https://kkrgenaiinnovations.com/

---

## Most Common Problems & Solutions

---

### ❌ Problem 1: `pip install face-recognition` fails

**Error message:**
```
ERROR: Failed building wheel for dlib
```

**Why this happens:**
The `dlib` library (which powers face recognition) needs to be compiled from source code.
This requires build tools to be installed.

**Solution for Windows:**

**Step 1:** Install Visual Studio Build Tools
- Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
- Select "Desktop development with C++"
- Install and restart your computer

**Step 2:** Install cmake first
```bash
pip install cmake
pip install dlib
pip install face-recognition
```

**Alternative Solution (Easier):**
Download pre-built dlib wheel:
1. Go to: https://github.com/jloh02/dlib/releases
2. Download the `.whl` file for your Python version
3. Install it: `pip install dlib-19.24.2-cp310-cp310-win_amd64.whl`

---

### ❌ Problem 2: Camera not opening

**Error message:**
```
Error: Cannot open camera
```
or the camera window doesn't appear.

**Solutions:**

1. **Check camera connection** — Make sure webcam is plugged in

2. **Close other camera apps** — Close Zoom, Teams, Google Meet, etc.

3. **Change camera index** in `config.py`:
   ```python
   CAMERA_INDEX = 1  # Try 1, 2, 3 if 0 doesn't work
   ```

4. **Test camera manually:**
   ```python
   import cv2
   for i in range(5):
       cap = cv2.VideoCapture(i)
       if cap.isOpened():
           print(f"Camera found at index {i}")
           cap.release()
   ```

---

### ❌ Problem 3: `ModuleNotFoundError`

**Error examples:**
```
ModuleNotFoundError: No module named 'cv2'
ModuleNotFoundError: No module named 'face_recognition'
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
Make sure your virtual environment is **activated** before installing:

```bash
# Windows - Activate virtual environment
venv\Scripts\activate

# You should see (venv) at the start of command line
# Then install requirements
pip install -r requirements.txt
```

If still failing, install the specific package:
```bash
pip install opencv-python      # for cv2
pip install face-recognition   # for face_recognition
pip install flask              # for flask
```

---

### ❌ Problem 4: Face not being detected

**Symptoms:**
- Camera opens but no green box around face
- "No face detected" message keeps showing

**Solutions:**

1. **Improve lighting** — Sit near a window or lamp
2. **Come closer to camera** — Be 1-3 feet away
3. **Remove glasses temporarily** during registration
4. **Clean camera lens**
5. **Ensure stable internet** (not needed, but server must be running)

---

### ❌ Problem 5: Wrong person recognized / Low accuracy

**Symptoms:**
- System says "John" when "Jane" is in front of camera

**Solutions:**

1. **Re-register with more photos:**
   - Change in `config.py`: `REGISTRATION_PHOTOS = 50`
   - Delete old photos from `known_faces/Name_ID/` folder
   - Run `python register_face.py` again

2. **Make threshold stricter in `config.py`:**
   ```python
   CONFIDENCE_THRESHOLD = 0.45  # Lower = stricter
   ```

3. **Register in same lighting conditions** as where attendance will be taken

4. **Register from multiple angles** — Move head slightly left/right during registration

---

### ❌ Problem 6: Python not found

**Error:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Download Python from https://python.org
2. During installation, **CHECK** "Add Python to PATH"
3. Restart Command Prompt/Terminal
4. Try `python3` instead of `python`

---

### ❌ Problem 7: Flask web dashboard not opening

**Error:**
```
Address already in use
```

**Solution:**
Another app is using port 5000.

Change port in `config.py`:
```python
FLASK_PORT = 8080  # Try a different port
```

Then access: http://localhost:8080

---

### ❌ Problem 8: Memory Error

**Error:**
```
MemoryError during face encoding
```

**Solution:**
Your computer doesn't have enough RAM for processing.

In `config.py`, change to process fewer frames:
```python
FACE_DETECTION_MODEL = "hog"  # Use HOG instead of CNN (faster, less memory)
```

---

## Getting More Help

If you're still stuck, contact us:

| Channel | Link |
|---------|------|
| 🌐 Website | https://kkrgenaiinnovations.com/ |
| 💬 WhatsApp | +1 470-861-6312 |
| 💼 LinkedIn | https://www.linkedin.com/company/kkr-genai-innovations/about/ |
| 🐦 Twitter | https://x.com/kkr_genai_ |
| 📘 Facebook | https://www.facebook.com/kkrgenaiinnovations |
| 📸 Instagram | https://www.instagram.com/kkrgenaiinnovations/ |
