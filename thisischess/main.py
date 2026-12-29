
from fastapi import FastAPI, Request
# jinja2 permite realizar plantillas desde las cuales mostrar contenido dinamicamente
# podes retornarlas desde el backend esta bueno eso epico top tier
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import json
import lichess

# aca inicias las templates para que busquen en la carpeta templates
templates = Jinja2Templates(directory="templates")

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")



@app.get("/", include_in_schema=False)
def home():
    pass

@app.get("/top")
def get_top_players(request: Request):
    r = lichess.get("/api/player")
    data = json.loads(r.text)

    # aca retornas la respuesta con template basicamente diciendo con la template responde los datos en data
    return templates.TemplateResponse(request, "top-players.html.j2", data)
        

@app.get("/puzzle")
def get_puzzle(request: Request):
    r = lichess.get("/api/puzzle/next")
    if r:
        return 200
    else:
        return 404