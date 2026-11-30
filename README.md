# Student Management System

A beginner-level web application built using Python, Flask, HTML, CSS, and JSON.

## Project Overview

The Student Management System allows users to manage student records through a simple web interface.

## Features

- Admin login
- Dashboard with total student count
- Add new students
- View student records
- Search students by name or ID
- Edit student information
- Delete student records
- Persistent data storage using JSON

## Security Improvements

As part of my introductory learning in Web Application Security, I implemented:

- Password hashing using Werkzeug
- Password verification using `check_password_hash()`
- Environment variables for sensitive configuration using `.env`
- A randomly generated Flask secret key
- Basic session handling and logout functionality

**Note:** These are introductory security improvements. The application is not production-ready and requires additional security controls.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JSON
- Werkzeug
- python-dotenv

## Project Structure

```text
Student_Management_System/
├── app.py
├── setup_security.py
├── requirements.txt
├── README.md
├── .gitignore
├── students.json
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── add_student.html
│   └── edit_student.html
└── static/
    └── style.css
```

## How to Run

1. Install Python.
2. Clone or download this repository.
3. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

4. Generate local security settings:

```bash
py setup_security.py
```

5. Run the application:

```bash
py app.py
```

6. Open your browser and visit:

`http://127.0.0.1:5000`

## Learning Goals

This project was an opportunity to practice Python web development, understand Flask application structure, work with JSON data, and explore introductory web application security concepts.

## Disclaimer

This is an educational project developed for learning and experimentation. Do not use real student data or deploy it publicly as a production application.