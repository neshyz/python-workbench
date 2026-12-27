
from fastapi import FastAPI
from lichess import *



app = FastAPI()


@app.get("/")
def home():
    return {"message": "hbolaaaaa"}

@app.get("/top")
def get_top_players():
    r = api_get("/api/player")
    if not r:
        raise RuntimeError(f"la API respondio mal che {r.status_code}")
    file_write_response(r)
    


get_top_players()