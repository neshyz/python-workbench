import os
import requests
import time
import json
from dotenv import load_dotenv

# dotenv lee las variables de entorno que estan en `.env` y las inserta al programa para que puedan
# ser leídas mediante `os.getenv`.
# si no usaras dotenv no podrias hacer esto, `os.getenv` solo leería variables de entorno del sistema
# tendrias que setear la variable de entorno desde la cli
load_dotenv()

API_TOKEN = os.getenv("API_TOKEN", None)
API_URL = "https://lichess.org"



# en python podes usar booleanos de formas, a veces, no intuitivas
# como por ejemplo comparar una variable con 'None' pero, segun el entorno, compararla
# con un rango de valores, sirviendo como macro.
# en este caso sirve para comparar con None, que es como decir: `if API_TOKEN == null`
if not API_TOKEN:
    # raise es como throw en java
    # RuntimeError es una exception, hay varios tipos de exceptions, las exceptions son clases, como en java,
    # que definen posibles tipos de errores. 
    raise RuntimeError("LiChess API_TOKEN not found")


# realizar una request, el proceso se queda colgado??
r = requests.get(API_URL)


# una comparacion booleana, en este caso, se utiliza para comparar `r` con un rango,
# en este caso, si `r` esta entre 200 y 399, lo que significa que la respuesta es positiva.
# si no fuera positiva, se considera un failure.
# es como un overwrite del booleano sobre el contexto de la clase requests.Response.
# o algo asi.
if not r:
    raise Exception(f"Failure against LiChess API: {r.status_code}")
else:
    print(f"LiChess responded {r.status_code}, which seems fine")








def get_content_type(r: requests.Response):
    if str(r.headers.get("Content-Type")).startswith("text/html"):
        return ".html" 
    else:
        return ".json"


def file_write_response(r: requests.Response):
    file_name = f"responses/{time.strftime(f"%y-%m-%d-%H-%m-%S{get_content_type(r)}")}"
    with open(file_name, "w", encoding="utf-8") as file:
        if not file:
            raise RuntimeError(f"file not writable or not existent {file.name}")
        return file.write(json.dumps(r.json(), indent=4, ensure_ascii=False))



def api_get(endpoint: str, **kwargs: str) -> requests.Response:
    r = requests.get(f"{API_URL}{endpoint}", kwargs)
    if not r:
        raise RuntimeWarning(f"api_get responded {r.status_code}")
    return r