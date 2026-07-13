# Student API

A RESTful Student API developed using **Django** and **Django REST Framework**. This project provides CRUD (Create, Read, Update, Delete) operations for managing student records with proper validation and SQLite database integration.

## 🚀 Features

- Create a new student record
- Retrieve all students
- Retrieve a student by ID
- Update student information
- Delete a student
- Input validation
- Django Admin integration
- SQLite database
- RESTful API endpoints

## 🛠️ Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- REST API

## 📋 Student Model

The Student model includes the following fields:

- Full Name
- Email
- Phone Number
- Age
- Gender
- Course
- Address
- Created Date

## ✅ Validations

- Full Name is required
- Email must be unique
- Age must be between 16 and 60
- Phone Number accepts only numeric values

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/Alisha880/Student-API.git
```

2. Navigate to the project folder:

```bash
cd Student-API
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply migrations:

```bash
python manage.py migrate
```

7. Run the development server:

```bash
python manage.py runserver
```
## 📄 License

This project was developed for learning and academic purposes.
