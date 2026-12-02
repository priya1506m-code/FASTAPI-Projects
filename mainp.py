from fastapi import FastAPI,Request,Query
app = FastAPI()

students = [
    {"id": 1, "name": "Arun", "course": "Python"},
    {"id": 2, "name": "Priya", "course": "Java"},
    {"id": 3, "name": "Rahul", "course": "Python"},
    {"id": 4, "name": "Anu", "course": "Java"}
]
#filtering
@app.get("/course")
def get_course(cour: str):

    result = [] #empty return result list to add the data to the corresponding condition

    for student in students:
        if student["course"].lower() == cour.lower():
            result.append(student)

    return result

#Query is used for validating the data received through thr request
#optional values
@app.get("/cour")
def get_limit (limit :int = Query(default = 0,gt = 10, le = 100)):
    return{
        "limited values" : limit
    }
