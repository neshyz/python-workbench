from fastapi import FastAPI
from mysql import lifespan
import get


# handler principal de la API que permite interactuar con ella,
# parecido a express o nodejs, en este caso, inicializamos un modulo de la aplicacion
# usando este modulo se inicializarán rutas y configuraciones
# LIFESPAN:  no se pero referencia a algo ahi de mysql.py que hace cosas para la base de datos todavia no lo cazo del todo
app = FastAPI(lifespan=lifespan)

# incluir una ruta que esta en un archivo externo
app.include_router(
    get.router
)