from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.connection import Base, get_db


# Test Database
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


# Reset database before every test
def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_home():
    setup_function()

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running Successfully"


def test_create_student():
    setup_function()

    response = client.post(
        "/api/v1/students/",
        json={
            "name": "Ali Ahmed",
            "email": "ali@example.com",
            "age": 22,
            "course": "Software Engineering",
            "marks": 85.5
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Ali Ahmed"


def test_get_all_students():
    setup_function()

    client.post(
        "/api/v1/students/",
        json={
            "name": "Sara Khan",
            "email": "sara@example.com",
            "age": 21,
            "course": "Computer Science",
            "marks": 90
        }
    )

    response = client.get("/api/v1/students/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_by_id():
    setup_function()

    create_response = client.post(
        "/api/v1/students/",
        json={
            "name": "Ahmed",
            "email": "ahmed@example.com",
            "age": 23,
            "course": "AI",
            "marks": 88
        }
    )

    student_id = create_response.json()["id"]

    response = client.get(f"/api/v1/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Ahmed"


def test_update_student():
    setup_function()

    create_response = client.post(
        "/api/v1/students/",
        json={
            "name": "Usman",
            "email": "usman@example.com",
            "age": 24,
            "course": "IT",
            "marks": 75
        }
    )

    student_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/students/{student_id}",
        json={"marks": 95}
    )

    assert response.status_code == 200
    assert response.json()["marks"] == 95


def test_delete_student():
    setup_function()

    create_response = client.post(
        "/api/v1/students/",
        json={
            "name": "Hassan",
            "email": "hassan@example.com",
            "age": 22,
            "course": "Software Engineering",
            "marks": 80
        }
    )

    student_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/students/{student_id}")

    assert response.status_code == 200

    get_response = client.get(f"/api/v1/students/{student_id}")

    assert get_response.status_code == 404


def test_invalid_student_data():
    setup_function()

    response = client.post(
        "/api/v1/students/",
        json={
            "name": "A",
            "email": "invalid-email",
            "age": -5,
            "course": "AI",
            "marks": 150
        }
    )

    assert response.status_code == 422


def test_duplicate_email():
    setup_function()

    student_data = {
        "name": "Ali Ahmed",
        "email": "duplicate@example.com",
        "age": 22,
        "course": "AI",
        "marks": 85
    }

    first_response = client.post(
        "/api/v1/students/",
        json=student_data
    )

    second_response = client.post(
        "/api/v1/students/",
        json=student_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409