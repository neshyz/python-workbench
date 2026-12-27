MYSQL_IP = "localhost"
MYSQL_USER = "neshy"
MYSQL_PASSWORD = "neshy"
MYSQL_PORT = "3306"
MYSQL_DB = "thisisfastapi"

MYSQL_URL = f"mysql+pymsql://{MYSQL_DB}:{MYSQL_PASSWORD}:{MYSQL_IP}:{MYSQL_PORT}/{MYSQL_USER}"


from sqlmodel import create_engine, SQLModel, Session
from contextlib import asynccontextmanager
from fastapi import FastAPI



# engine, handle, se entiende como un controlador de la conexion a la base de datos?
engine = create_engine(MYSQL_URL, echo=True)


# supongo que SQLModel contiene metodos para crear modelos de bases de datos, 
# metadata no se que goma significaría, pero en conjunto esta línea lo que hace
# es construir la base de datos y tablas necesarias
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)



# esto es lo que no entiendo bien, por alguna razon el trabajo de crear el schema se hace de forma lo mas confusa posible
# supongo que tiene sentido, pero "app" que significa? 
# ahh ya entendi, es el handler de FastAPi y se lo voy a pasar yo después a través de main.py, ves que soy down
# el lifespan igual no lo termino de entender porque el mogolico que estoy mirando para hacer esto no explica nada
# la palabra "lifespan" dice mucho y poco a la vez 
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield 




def get_session():
    with Session(engine) as session:
        yield session