
from fastapi import FastAPI, Request, HTTPException, status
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

@app.get("/fide/player/{player_id}")
def fide_player(request: Request, player_id: int):
    r = lichess.get(f"/api/fide/player/{player_id}")
    if r:
        print("returning r as json")
        return r.json()
    else:
        print("raising exception")

        data = None
        detail = None
        try:
            data = json.loads(r.text)
            detail = data['detail']
        except json.JSONDecodeError:
            data = {}
            detail = "Page not found"




        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = detail)


# TODO: fide player searching