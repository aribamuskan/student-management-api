# Student Management REST API

A professional RESTful API built with FastAPI and SQLAlchemy to manage student records. This project demonstrates backend development fundamentals, CRUD operations, database integration, data validation, error handling, and automated testing.

## Features

- Create new student records.
- Retrieve all students.
- Retrieve a student by ID.
- Update existing student information.
- Delete student records.
- Search students by name, email, or course.
- Pagination using skip and limit.
- Email uniqueness validation.
- Input validation using Pydantic.
- Centralized database session management.
- Error handling with appropriate HTTP status codes.
- Automated API testing using Pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming Language |
| FastAPI | REST API Framework |
| SQLAlchemy | ORM |
| SQLite | Database |
| Pydantic | Data Validation |
| Pydantic Settings | Configuration Management |
| Uvicorn | ASGI Server |
| Pytest | Automated Testing |
| HTTPX | API Testing Support |

## Project Structure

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
│   ├── __init__.py
│   └── test_students.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd student-management-api
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
APP_NAME="Student Management API"
APP_VERSION="1.0.0"
DATABASE_URL="sqlite:///./students.db"
DEBUG=True
```

### 7. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `/docs`
- ReDoc: `/redoc`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Health check |
| POST | `/api/v1/students/` | Create student |
| GET | `/api/v1/students/` | Get all students |
| GET | `/api/v1/students/{id}` | Get student by ID |
| GET | `/api/v1/students/search?search=Ali` | Search students |
| PATCH | `/api/v1/students/{id}` | Update student |
| DELETE | `/api/v1/students/{id}` | Delete student |

## Example Request

### Create Student

**POST** `/api/v1/students/`

Request Body:

```json
{
    "name": "Ali Ahmed",
    "email": "ali@example.com",
    "age": 22,
    "course": "Software Engineering",
    "marks": 85.5
}
```

## Automated Testing

This project includes automated tests for the main API functionalities.

Run tests using:

```bash
python -m pytest -v
```

### Test Results

- Total Tests: 8
- Passed: 8
- Failed: 0

All 8 automated tests passed successfully.

## Learning Outcomes

Through this project, the following backend development concepts were implemented:

- RESTful API Development
- CRUD Operations
- SQLAlchemy ORM
- Database Integration
- Pydantic Data Validation
- Dependency Injection
- Service Layer Architecture
- Exception Handling
- API Testing
- Environment Configuration

## Future Improvements

- User Authentication and Authorization
- JWT-based Security
- PostgreSQL Integration
- Database Migrations with Alembic
- Docker Containerization
- CI/CD Pipeline

## Author

Developed as part of a practical Backend Development and AI Engineering portfolio.