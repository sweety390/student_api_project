
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student Records API")

# Temporary student database
students = []
next_id = 1


# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Student Records API"
    }


# 1. GET - Retrieve all students
@app.get("/students")
def get_students():
    return students


# GET - Retrieve student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 2. POST - Register a new student
@app.post("/students", status_code=201)
def add_student(student: Student):
    global next_id

    new_student = student.model_dump()
    new_student["id"] = next_id

    students.append(new_student)
    next_id += 1

    return {
        "message": "Student registered successfully",
        "student": new_student
    }


# 3. PUT - Update complete student record
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for student in students:
        if student["id"] == student_id:

            student.update(updated_student.model_dump())

            return {
                "message": "Student record updated successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 4. PATCH - Update selected student fields
class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    course: str | None = None
    marks: float | None = None


@app.patch("/students/{student_id}")
def patch_student(student_id: int, updates: StudentUpdate):

    for student in students:
        if student["id"] == student_id:

            updated_data = updates.model_dump(exclude_unset=True)

            student.update(updated_data)

            return {
                "message": "Selected fields updated successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. DELETE - Delete student record
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

