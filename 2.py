from FASTAPI import FastAPI


app = FastAPI()

#Definir la ruta 
@app.get("/")

#Funciones
def read_root():
    return {"Hello": "World"}

#Definir la ruta datos de usuario
@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id}

def read_password(password: str):
    return {"password": password}

def read_validacion(validacion: bool):
    return {"validacion": validacion}



