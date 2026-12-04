from fastapi import APIRouter
router = APIRouter(
    prefix = "/lawyers",
    tags= ["lawyers"])

@router.get("/")
def get_lawyers():
    return{
        "message" : "all lawyers"
    }

@router.post("/")
def create_lawyer():
    return {"message": "Lawyer created"}

# GET employee by ID
@router.get("/{emp_id}")
def get_lawyer(emp_id: int):
    return {"employee_id": emp_id}