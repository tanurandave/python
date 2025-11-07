"""
Facial Attendance (face detection + logging) using OpenCV.

This script detects faces from the default camera and logs a timestamp each time a face is detected.
Requires: opencv-python

Usage:
    python attendance.py

Notes:
- This is a simple face DETECTION demo (not robust face recognition). For identification you'd need labeled faces and a recognition library.
"""
import cv2
import csv
import os
from datetime import datetime

CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'


def main(output_csv='attendance.csv'):
    face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print('Cannot open camera')
        return
    os.makedirs(os.path.dirname(output_csv) or '.', exist_ok=True)
    with open(output_csv, 'a', newline='') as f:
        writer = csv.writer(f)
        # If file empty, write header
        if f.tell() == 0:
            writer.writerow(['timestamp'])

        print('Press q to quit. Faces detected will be logged to', output_csv)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.imshow('Attendance - Press q to quit', frame)

            if len(faces) > 0:
                # log timestamp
                ts = datetime.now().isoformat()
                writer.writerow([ts])
                f.flush()

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
