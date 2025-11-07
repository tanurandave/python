# Facial Recognition Attendance (demo)

This script uses OpenCV's Haar cascade to detect faces from the webcam and logs a timestamp to `attendance.csv` each time a face is seen.

Requirements
- opencv-python

Run
```powershell
python .\attendance.py
```

Notes
- This demonstrates face DETECTION only. For identification, you'd need a face recognition pipeline and labeled known faces.
- On first run, allow access to camera and ensure a camera is connected.
