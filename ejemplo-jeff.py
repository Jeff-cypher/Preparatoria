#Api
from fastapi import FastAPI

app = FastAPI()

@app.get ("/")
def leer_raiz():
    return {"Hola": "Danilo"}

@app.get ("/items/{item_id}")
def leer_item(item_id: int):
    return {"item_id": item_id}

