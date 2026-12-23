from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse
from app.services import student_service


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Create Student
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    try:
        return student_service.create_student(db, student)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Student with this email already exists."
        )


# Get All Students
@router.get("/", response_model=list[StudentResponse])
def get_students(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return student_service.get_students(db, skip, limit)


# Search Students
@router.get("/search", response_model=list[StudentResponse])
def search_students(
    search: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    return student_service.search_students(db, search)


# Get Student By ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = student_service.get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return student


# Update Student
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated_student = student_service.update_student(
            db, student_id, student
        )

        if not updated_student:
            raise HTTPException(
                status_code=404,
                detail="Student not found."
            )

        return updated_student

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Student with this email already exists."
        )


# Delete Student
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    deleted_student = student_service.delete_student(db, student_id)

    if not deleted_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "message": "Student deleted successfully.",
        "student_id": student_id
    }