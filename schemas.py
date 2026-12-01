from pydantic import BaseModel,Field
from fastapi import FastAPI

app = FastAPI()

class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(ge=18, le=60)
    course: str = "Computer Science"
    email: str | None = None

@app.post("/students")
def create(student: Student):
    return {
        "msg": "Student created",
        "student": student
    }

#A simple task:
#Create a Product Pydantic model with these requirements:
#name: string, minimum 3 characters.
#price: float, greater than zero.
#quantity: integer, default value 1.
#description: optional string.

class Product(BaseModel):
    name : str = Field(minimum_length  = 3)
    price : float = Field(gt = 0)
    quantity : int = 1
    description:str | None = None


@app.post("/products")
def get_prod(prod : Product):
    return {
        "msg" : "product created successfully",
        "product" : prod
    }

class Customer(BaseModel):
    name: str
    email: str

class Product(BaseModel):
    name: str
    price: float

class Order(BaseModel):
    order_id: int
    customer: Customer
    product: Product

@app.post("/orders")
def create_order(order: Order):
    return {
        "message": "Order created successfully",
        "order": order
    }


#practice exercise:
#Create these two models:

#Address
#- city: string
#- pincode: integer
#Student
#- name: string
#- age: integer
#- address: Address

class Address(BaseModel):
    city :str
    pincode : int


class Student(BaseModel):
    name : str
    age : int
    address : Address

@app.post("/Studentshell")
def create_stud (stud : Student):
    return{
        "msg" : "student created successfully",
        "student details" : stud
    }


