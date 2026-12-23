# 🎓 Student Management System

A Student Management System built with **Python, FastAPI, SQLAlchemy, SQLite, and Streamlit**. This project provides RESTful APIs and an interactive web dashboard to manage student records efficiently.

## 🚀 Live Demo

**Try the application here:**

[🌐 Student Management System — Live App](https://student-management-api-ghnnbb5hfab9s7eyjy5dmt.streamlit.app/)

## 📂 GitHub Repository

[View Source Code on GitHub](https://github.com/aribamuskan/student-management-api)

## ✨ Features

- **Dashboard:** View total students, active students, and available courses.
- **Add Students:** Register new students with validated information.
- **View Students:** Display student records in a structured table.
- **Search Students:** Search by student name, email, or course.
- **Update Students:** Edit existing student information.
- **Delete Students:** Remove student records.
- **RESTful API:** Perform CRUD operations through FastAPI endpoints.
- **Data Validation:** Validate request data using Pydantic.
- **Database Management:** Store and manage records using SQLAlchemy ORM and SQLite.
- **Error Handling:** Handle invalid requests, duplicate emails, and missing records.
- **Automated Testing:** Test API functionality using Pytest.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Streamlit | Interactive web dashboard |
| SQLAlchemy | ORM and database operations |
| SQLite | Database |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 🏗️ Project Architecture

```text
student-management-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── students.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── database/
│   │   └── connection.py
│   │
│   ├── models/
│   │   └── student.py
│   │
│   ├── schemas/
│   │   └── student.py
│   │
│   ├── services/
│   │   └── student_service.py
│   │
│   └── main.py
│
├── tests/
│   └── test_students.py
│
├── streamlit_app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/students/` | Create a student |
| GET | `/api/v1/students/` | Get all students |
| GET | `/api/v1/students/{student_id}` | Get student by ID |
| GET | `/api/v1/students/search` | Search students |
| PATCH | `/api/v1/students/{student_id}` | Update student |
| DELETE | `/api/v1/students/{student_id}` | Delete student |
| GET | `/` | Home endpoint |
| GET | `/health` | Health check |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/aribamuskan/student-management-api.git
```

### 2. Navigate to the project directory

```bash
cd student-management-api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
APP_NAME="Student Management API"
APP_VERSION="1.0.0"
DATABASE_URL="sqlite:///./students.db"
DEBUG=True
```

### 7. Run the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

Open the API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### 8. Run the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run streamlit_app.py
```

The dashboard will open in your browser.

## 🧪 Run Tests

Execute the automated test suite:

```bash
pytest -v
```

## 🎯 Project Purpose

This project was developed to strengthen practical skills in backend development, REST API design, database integration, data validation, and interactive dashboard development.

It demonstrates the implementation of a structured backend architecture combined with a user-friendly Streamlit interface.

## 👩‍💻 Developer

**Ariba Saleem**

BS Software Engineering Student

GitHub: [@aribamuskan](https://github.com/aribamuskan)

---

⭐ If you find this project useful, consider giving it a star!