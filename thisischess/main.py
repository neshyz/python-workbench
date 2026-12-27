
from fastapi import FastAPI
import lichess



app = FastAPI()


@app.get("/")
def home():
    return {"message": "hbolaaaaa"}

@app.get("/top")
def get_top_players():
    r = lichess.get("/api/player")

@app.get("/puzzle")
def get_puzzle():
    r = lichess.get("/api/puzzle/next")

#get_puzzle()