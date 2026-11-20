from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return f"Welcome To My Page"

@app.get("/about")
def about():
    name = "Just Testing"
    age = 19
    course = "linguistic"

    return {
"Student_Name": name,
"Student_Age": age,
"Course_Of_Study": course}

@app.get("/School")
def school():
    sch_name = "School"
    Location = "Ali-Express"

    return f'''
School: {sch_name}
location: {Location}'''


@app.get("/about/{id}")
def parameter(id: int):
    return {
        "id": id
    }

@app.get("/search")
def search(name: str, category: str):
    return{
        "name": name,
        "category": category
    }