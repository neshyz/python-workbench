
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates

import lichess

templates = Jinja2Templates(directory="templates")

app = FastAPI()


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    pass

@app.get("/top")
def get_top_players():
    r = lichess.get("/api/player")

@app.get("/puzzle")
def get_puzzle(request: Request):
    r = lichess.get("/api/puzzle/next")
    return templates.TemplateResponse(request, "home")
#get_puzzle()