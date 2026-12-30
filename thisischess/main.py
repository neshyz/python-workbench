
from fastapi import FastAPI, Request, HTTPException, status
# jinja2 permite realizar plantillas desde las cuales mostrar contenido dinamicamente
# podes retornarlas desde el backend esta bueno eso epico top tier
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as SHTTPException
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
        

@app.get("/api/puzzle")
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
        data = json.loads(r.text)
        return templates.TemplateResponse(request, "player.html.j2", data)
    else:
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














'''
    exception handlers: todo error que ocurra se llama a este callback y lo podemos interceptar, es como si fuera
    un hook, en lugar de que el mismo `starlette` se haga cargo, nosotros nos hacemos cargo y le mostramos
    al usuario un html coso

    `starlette` es con lo que está construido fastapi, son building blocks encima de mas building blocks, basicamente
    como funciona la CS.
'''
@app.exception_handler(SHTTPException)
def general_http_exception_handler(request: Request, exception: SHTTPException):
        message = (
            exception.detail
            if exception.detail
            else "Ocurrio un error. XD"
        )

        if request.url.path.startswith("/api"):
            return JSONResponse(
                status_code=exception.status_code,
                content={"detail": message}
            )
        else:
            return templates.TemplateResponse(
                request,
                "error.html.j2",
                {
                    "status_code": exception.status_code,
                    "title": exception.status_code,
                    "message": message
                },
                status_code=exception.status_code
            )


'''
    exception handler:  RequestValidationError

    este tipo de error que cazamos es distinto, a ver si consigo comparar:

    - SHTTPException:  si llamas a `/fide/player/1` y el player no existe, salta ese callback
    - RequestValidationError:  si llamas a `/fide/player/kgmfkgmfsgkm` saltaria ESTE callback

    osea la diferencia sería, `StarletteHTTPException` saltará cuando una consulta está validada pero el contenido al que
    se intenta acceder o la consulta es inválida?

    O sea el error es distinto, porque `/fide/player/mhodgmhdgokmh` directamente es una consulta rota.

    Por eso se llama `ValidationError`. Es un error de validación. La consulta te pedía un integer, pasaste un string.
    
     
'''

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
        if request.url.path.startswith("/api"):
            return JSONResponse(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                content={"detail": exception.errors()}
            )
        else:
            return templates.TemplateResponse(
                request,
                "error.html.j2",
                {
                    "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
                    "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
                    "message": "Request invalida XDDD"
                },
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
            )
