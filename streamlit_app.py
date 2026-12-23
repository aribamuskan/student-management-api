import streamlit as st
import pandas as pd

from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from pydantic import ValidationError

from app.database.connection import engine, SessionLocal, Base
from app.models.student import Student

from app.schemas.student import StudentCreate, StudentUpdate

from app.services.student_service import (
    create_student,
    get_students,
    get_student_by_id,
    search_students,
    update_student,
    delete_student
)


# Database Setup
Base.metadata.create_all(bind=engine)


# Page Configuration
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)


# App Title
st.title("🎓 Student Management System")
st.write("Manage student records efficiently.")


# Sidebar Navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select an option",
    [
        "Dashboard",
        "Add Student",
        "View Students",
        "Search Students",
        "Update Student",
        "Delete Student"
    ]
)


# Helper Function
def display_students(students):

    if not students:
        st.info("No student records found.")
        return

    student_data = [
        {
            "ID": student.id,
            "Name": student.name,
            "Email": student.email,
            "Age": student.age,
            "Course": student.course,
            "Marks": student.marks,
            "Active": student.is_active
        }
        for student in students
    ]

    df = pd.DataFrame(student_data)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# Dashboard
if menu == "Dashboard":

    st.header("📊 Dashboard Overview")

    db = SessionLocal()

    try:

        total_students = db.query(Student).count()

        active_students = (
            db.query(Student)
            .filter(Student.is_active == True)
            .count()
        )

        available_courses = (
            db.query(func.count(func.distinct(Student.course)))
            .scalar()
        )

    finally:
        db.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total_students)

    col2.metric("Active Students", active_students)

    col3.metric("Available Courses", available_courses)

    st.success("Database connected successfully!")


# Add Student
elif menu == "Add Student":

    st.header("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        email = st.text_input("Email Address")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            step=1
        )

        course = st.text_input("Course")

        marks = st.number_input(
            "Marks",
            min_value=0.0,
            max_value=100.0,
            step=0.5
        )

        submitted = st.form_submit_button("Add Student")

        if submitted:

            try:

                student_data = StudentCreate(
                    name=name,
                    email=email,
                    age=int(age),
                    course=course,
                    marks=marks
                )

                db = SessionLocal()

                try:

                    new_student = create_student(db, student_data)

                    st.success(
                        f"Student {new_student.name} added successfully!"
                    )

                except IntegrityError:

                    db.rollback()

                    st.error("This email address is already registered.")

                finally:
                    db.close()

            except ValidationError as error:

                for issue in error.errors():
                    st.error(issue["msg"])


# View Students
elif menu == "View Students":

    st.header("👨‍🎓 All Students")

    db = SessionLocal()

    try:

        students = get_students(
            db,
            skip=0,
            limit=1000
        )

        st.write(f"Total Records: {len(students)}")

        display_students(students)

    finally:
        db.close()


# Search Students
elif menu == "Search Students":

    st.header("🔍 Search Students")

    search_query = st.text_input(
        "Search by Name, Email or Course",
        placeholder="Enter student name, email or course..."
    )

    if search_query:

        db = SessionLocal()

        try:

            results = search_students(db, search_query)

            st.write(f"Search Results: {len(results)}")

            display_students(results)

        finally:
            db.close()

    else:

        st.info("Enter a name, email or course to search.")


# Update Student
elif menu == "Update Student":

    st.header("✏️ Update Student")

    db = SessionLocal()

    try:

        student_ids = [
            student.id
            for student in get_students(db, skip=0, limit=1000)
        ]

        if not student_ids:

            st.warning("No students available to update.")

        else:

            selected_id = st.selectbox(
                "Select Student ID",
                student_ids
            )

            student = get_student_by_id(db, selected_id)

            if student:

                st.subheader(f"Update: {student.name}")

                with st.form("update_student_form"):

                    name = st.text_input(
                        "Student Name",
                        value=student.name
                    )

                    email = st.text_input(
                        "Email Address",
                        value=student.email
                    )

                    age = st.number_input(
                        "Age",
                        min_value=1,
                        max_value=100,
                        value=student.age
                    )

                    course = st.text_input(
                        "Course",
                        value=student.course
                    )

                    marks = st.number_input(
                        "Marks",
                        min_value=0.0,
                        max_value=100.0,
                        value=float(student.marks)
                    )

                    is_active = st.checkbox(
                        "Active Student",
                        value=student.is_active
                    )

                    submitted = st.form_submit_button("Update Student")

                    if submitted:

                        try:

                            student_data = StudentUpdate(
                                name=name,
                                email=email,
                                age=int(age),
                                course=course,
                                marks=marks,
                                is_active=is_active
                            )

                            updated_student = update_student(
                                db,
                                selected_id,
                                student_data
                            )

                            if updated_student:

                                st.success(
                                    "Student updated successfully!"
                                )

                                st.rerun()

                        except ValidationError as error:

                            for issue in error.errors():
                                st.error(issue["msg"])

                        except IntegrityError:

                            db.rollback()

                            st.error(
                                "This email address is already registered."
                            )

    finally:
        db.close()


# Delete Student
elif menu == "Delete Student":

    st.header("🗑️ Delete Student")

    db = SessionLocal()

    try:

        student_ids = [
            student.id
            for student in get_students(db, skip=0, limit=1000)
        ]

        if not student_ids:

            st.warning("No students available to delete.")

        else:

            selected_id = st.selectbox(
                "Select Student ID",
                student_ids
            )

            student = get_student_by_id(db, selected_id)

            if student:

                st.warning(
                    f"Selected Student: {student.name}"
                )

                st.write(f"Email: {student.email}")

                st.write(f"Course: {student.course}")

                confirm = st.checkbox(
                    "I confirm that I want to delete this student."
                )

                if st.button("Delete Student", type="primary"):

                    if confirm:

                        deleted_student = delete_student(
                            db,
                            selected_id
                        )

                        if deleted_student:

                            st.success(
                                f"{deleted_student.name} deleted successfully!"
                            )

                            st.rerun()

                    else:

                        st.error("Please confirm before deleting.")

    finally:
        db.close()