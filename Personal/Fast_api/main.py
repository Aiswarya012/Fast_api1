from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def home():
    return "HELLO HOMIES!"


@app.get("/greet")
def greet():
    return "GOOD MORNING!!!"


@app.get("/greet/{name}")
def greet_name(name: str, age: int):
    return ("HELLO GURL", name, age)


##POST METHOD
class Student(BaseModel):
    name: str
    age: int
    roll: int


@app.post("/create_student")
def create_student(student: Student):
    return {"age": student.age, "name": student.name, "roll": student.roll}
