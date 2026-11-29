from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
app = FastAPI()

templates = Jinja2Templates(directory = "templates")

posts = ["Learning Python", "Learning FastAPI", "Learning HTML"]
#primarily an list type but it contains an dictionary - key and value pair.

@app.get("/home")
def home(request : Request):
    return templates.TemplateResponse(request = request,name = "home.html", context = {"posts" : posts}, context = {"age" : 20})