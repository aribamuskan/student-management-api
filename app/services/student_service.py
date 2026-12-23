from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate


# Create Student
def create_student(db: Session, student: StudentCreate):

    db_student = Student(**student.model_dump())

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# Get All Students
def get_students(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    return (
        db.query(Student)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Get Student By ID
def get_student_by_id(db: Session, student_id: int):

    return (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )


# Search Students
def search_students(db: Session, search: str):

    return (
        db.query(Student)
        .filter(
            or_(
                Student.name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
                Student.course.ilike(f"%{search}%")
            )
        )
        .all()
    )


# Update Student
def update_student(
    db: Session,
    student_id: int,
    student_data: StudentUpdate
):

    db_student = get_student_by_id(db, student_id)

    if not db_student:
        return None

    update_data = student_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_student, key, value)

    db.commit()
    db.refresh(db_student)

    return db_student


# Delete Student
def delete_student(db: Session, student_id: int):

    db_student = get_student_by_id(db, student_id)

    if not db_student:
        return None

    db.delete(db_student)
    db.commit()

    return db_student