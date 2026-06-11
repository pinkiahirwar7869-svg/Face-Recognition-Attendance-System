Face Recognition Attendance System
  A Python-based face recognition attendance system that uses OpenCV, Tkinter GUI, and MySQL database to automate student attendance. The system captures faces, trains a recognition model, and logs attendance records in real time.

Project Structure-
   main.py – Entry point with Tkinter GUI dashboard

   train.py – Trains face recognition model using OpenCV

   login.py – Handles user login and authentication

   student.py – Student management module (add/update student info)

   developer.py – Developer info/help section

   atten.csv – Attendance records stored in CSV format

   classifier.xml – Trained Haar cascade model for face detection

   Face_Picture/ – Folder containing captured face images for training

   Data/ – Additional dataset images

Features
  Face Detection using Haar cascades

  Face Recognition with OpenCV LBPH algorithm

  Attendance Logging into CSV and MySQL database

  Tkinter GUI for user-friendly interface

  Student Management (add, update, delete student records)

  Secure Login for system access

  Developer Info section for credits/help

Tech Stack
  Python (OpenCV, Tkinter, PIL)

  MySQL for database storage

  CSV for quick attendance export

  Git for version control
