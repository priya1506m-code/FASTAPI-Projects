from fastapi import FastAPI
app = FastAPI()

posts = [
    {
        "id" : 1,
        "author" : "tanisha"
    }
]
#primarily an list type but it contains an dictionary - key and value pair.

@app.get("/")
def home():
    return{"message" :"hello world"}

@app.get("/api/posts")
def get_posts():
    return posts

@app.get("/student")
#decorator variable to specify the method along with the routes
def  student():
    return{
    "name": "Priya",
    "age": 21,
    "course": "Computer Science"
}



#Small Task - 1:
#Create a list called posts: with 3 dictionaries
posts = [
    {
        "id": 1,
        "author": "Tanisha",
        "title": "Learning Python"
    },
    {
        "id": 2,
        "author": "Priya",
        "title": "Learning FastAPI"
    },
    {
        "id": 3,
        "author": "Rahul",
        "title": "Learning Backend"
    }
]
#Create a GET endpoint /posts:
@app.get("/posts")
def posting():
    return posts
    
@app.get("/posts/2")
def posting_2():
    return posts[1]
