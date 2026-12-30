from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates


templates = Jinja2Templates(directory = "templates")


api = FastAPI()

@api.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html.j2")