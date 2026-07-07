from flask import Flask, render_template, request
from db import cursor
import cv2
import os

app = Flask(__name__)

# ======================================
# Haar Cascade Initialization
# ======================================

CASCADE_PATH = "haarcascade_frontalface_default.xml"

face_detector = cv2.CascadeClassifier(CASCADE_PATH)

if face_detector.empty():
    print("Haar Cascade file not found!")
else:
    print("Haar Cascade Loaded Successfully")

# ======================================
# Home Page
# ======================================

@app.route('/')
def home():
    return render_template("login.html")


# ======================================
# Login
# ======================================

@app.route('/login', methods=['POST'])
def login():

    role = request.form['role']
    username = request.form['username']
    password = request.form['password']

    # ==========================
    # ADMIN LOGIN
    # ==========================
    if role == "Admin":

        cursor.execute(
            """
            SELECT * FROM admins
            WHERE username=%s AND password=%s
            """,
            (username, password)
        )

        admin = cursor.fetchone()

        if admin:
            return render_template(
                "admin_dashboard.html",
                admin=admin
            )

    # ==========================
    # TEACHER LOGIN
    # ==========================
    elif role == "Teacher":

        cursor.execute(
            """
            SELECT *
            FROM teachers
            WHERE teacher_code=%s
            AND password=%s
            """,
            (username, password)
        )

        teacher = cursor.fetchone()

        if teacher:
            return render_template(
                "teacher_dashboard.html",
                teacher=teacher
            )

    # ==========================
    # STUDENT LOGIN
    # ==========================
    elif role == "Student":

        cursor.execute(
            """
            SELECT *
            FROM students
            WHERE usn=%s
            AND password=%s
            """,
            (username, password)
        )

        student = cursor.fetchone()

        if student:
            return render_template(
                "student_dashboard.html",
                student=student
            )

    return "Invalid Login"


# ======================================
# Run Flask
# ======================================

if __name__ == "__main__":
    app.run(debug=True)