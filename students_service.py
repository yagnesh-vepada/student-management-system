from fastapi import FastAPI,HTTPException, Query
from typing import Annotated,Optional

app = FastAPI(title="Students Service", description="API for managing students", version="1.0.0")

lst = {
    1:{"name":"yagnesh", "age":21, "course":"B.Tech"},
    2:{"name":"sachin", "age":22, "course":"B.Tech"}
}

@app.get("/")
def homepage():
    return {"message": "Welcome to the Students Service API!"}

@app.get("/all_students")
def list_of_all_students(student_id: Annotated[int, Query(title="any_student_id",description="enter the student id")]=1):
    return lst #returns all the students in the list

@app.get("/students/{student_id}")
def student_by_id(student_id: int):
    if student_id in lst:
        return lst[student_id]
    raise HTTPException(status_code=404,detail="student with specific id is not found")