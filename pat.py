from fastapi import FastAPI

app = FastAPI()

#DAY -3 of learning fastapi - path parameters

#Path parameter:
@app.get("/students/{student_id}")
def get_student(student_id : int):
    return {"student_id  " : student_id}
#path parmeters:

@app.get("/students/{student_id}")
def get_student(student_id : int):
    return {"student_id  " : student_id}


products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Mouse", "price": 500},
    {"id": 3, "name": "Keyboard", "price": 1200}
]

@app.get("/products/{product_id}")
def product_use(product_id : int ):
    for product in products:
        if(product["id"] == product_id):
            return product

raise HttpException(
    status_code = 404,
    detail = "Product not found"
)


