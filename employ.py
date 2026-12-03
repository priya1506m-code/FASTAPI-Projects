from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app =  FastAPI()

#post mehtod to receive the data from the client:

emps = []

#creating an pydantic model for the value and types of data required:
class Employee(BaseModel):
    name : str
    salary : int
    dept : str

#inorder to receive the data we need to build an post datapoint :
@app.post("/employees")
def employee_data(emp : Employee):

    new_employ = emp.model_dump()
     #this converts the data being received from the client into an python dictionary
    new_employ["id"] = len(emps) + 1
    emps.append(new_employ)

    return {
        "msg" :"Employee created successfully",
        "employee" : new_employ
    }


#retriving all the data being stored in the memeory
@app.get("/employees/{employee_id}")
def get_employ(employee_id: int):

    for e in emps:
        if e["id"] == employee_id:
            return e

    raise HTTPException(
    status_code=404,
    detail="Employee not found"
)
@app.put("/employees/{employee_id}")
def update_employee(employee_id : int,emp : EmployeeUpdate):
    for e in emps:
        if e["id"] == employee_id:

            e["name"] = emp.name
            e["salary"] = emp.salary
            e["dept"] = emp.dept

            return {
                "msg": "Employee updated successfully",
                "employee": e
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

    





