

from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
import json
import os
import uuid

# Load secret settings from .env
load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")

if not all([app.secret_key, ADMIN_USERNAME, ADMIN_PASSWORD_HASH]):
    raise RuntimeError("Missing security settings in .env")


# JSON file path
DATA_FILE = "students.json"

# Read students from JSON
def load_students():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save students to JSON
def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


# Login page

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if (
            username == ADMIN_USERNAME
            and check_password_hash(ADMIN_PASSWORD_HASH, password)
        ):
            session.clear()
            session["logged_in"] = True
            return redirect(url_for("dashboard"))

        flash("Invalid username or password")

    return render_template("login.html")


# Check login
def login_required():
    return session.get("logged_in")


# Dashboard
@app.route("/dashboard")
def dashboard():

    if not login_required():
        return redirect(url_for("login"))

    students = load_students()

    search = request.args.get("search", "").strip().lower()

    if search:
        students = [
            student for student in students
            if search in student["name"].lower()
            or search in student["student_id"].lower()
        ]

    all_students = load_students()

    return render_template(
        "dashboard.html",
        students=students,
        total=len(all_students)
    )


# Add new student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if not login_required():
        return redirect(url_for("login"))

    if request.method == "POST":

        students = load_students()

        student = {
            "id": str(uuid.uuid4()),
            "name": request.form.get("name", "").strip(),
            "student_id": request.form.get("student_id", "").strip(),
            "department": request.form.get("department", "").strip(),
            "level": request.form.get("level", "").strip(),
            "email": request.form.get("email", "").strip()
        }

        if not all([
            student["name"],
            student["student_id"],
            student["department"],
            student["level"],
            student["email"]
        ]):
            flash("Please fill in all fields")
            return render_template("add_student.html")

        if any(s["student_id"] == student["student_id"] for s in students):
            flash("Student ID already exists")
            return render_template("add_student.html")

        students.append(student)
        save_students(students)

        flash("Student added successfully!")
        return redirect(url_for("dashboard"))

    return render_template("add_student.html")


# Edit student
@app.route("/edit/<student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    if not login_required():
        return redirect(url_for("login"))

    students = load_students()

    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        updated_id = request.form.get("student_id", "").strip()

        if any(
            s["student_id"] == updated_id and s["id"] != student_id
            for s in students
        ):
            flash("Student ID already exists")
            return render_template("edit_student.html", student=student)

        student["name"] = request.form.get("name", "").strip()
        student["student_id"] = updated_id
        student["department"] = request.form.get("department", "").strip()
        student["level"] = request.form.get("level", "").strip()
        student["email"] = request.form.get("email", "").strip()

        if not all(student[field] for field in [
            "name", "student_id", "department", "level", "email"
        ]):
            flash("Please fill in all fields")
            return render_template("edit_student.html", student=student)

        save_students(students)

        flash("Student updated successfully!")
        return redirect(url_for("dashboard"))

    return render_template("edit_student.html", student=student)


# Delete student
@app.route("/delete/<student_id>", methods=["POST"])
def delete_student(student_id):

    if not login_required():
        return redirect(url_for("login"))

    students = load_students()

    students = [
        s for s in students if s["id"] != student_id
    ]

    save_students(students)

    flash("Student deleted successfully!")
    return redirect(url_for("dashboard"))


# Logout
@app.route("/logout")
def logout():

    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
