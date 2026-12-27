# con APIRouter, podes crear un router
from fastapi import APIRouter

router = APIRouter()

# y con este router, igual que con el handler de FastAPI()  creas tus rutas
@router.get("/")
async def root():
    return "Hola mundo"

# async, porque detrás de escenas la función se llamará de manera asíncrona, lo que pongamos
# dentro de root() podría demorar tiempo en ejecutarse, mientras tanto la aplicación seguirá
# funcionando