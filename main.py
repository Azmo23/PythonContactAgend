# SIMÓN ALZATE VELASQUEZ
# FICHA: 2996760

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import dbLite as connection
from database import *
from schemas import *

app = FastAPI(title="Api Contacts", 
            description="API for managing contacts",
            version="1.0.0")

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def lifespan(app: FastAPI):
    # Conectarse a la base de datos al iniciar la aplicación
    if connection.is_closed():
        connection.connect()
    connection.create_tables([Contacto])
    yield
    # Desconectarse de la base de datos al cerrar la aplicación
    if not connection.is_closed():
        connection.close()

# Conectarse y desconectarse de la base de datos de la API
# 
# @app.on_event("startup")
# def startup_event():
#     if connection.is_closed():
#         connection.connect()
#     connection.create_tables([Contacto])

# @app.on_event("shutdown")
# def shutdown_event():
#     if not connection.is_closed():
#         connection.close()


# CRUD de la API

#Funcion de agregar
@app.post("/api/v1/agregar")
async def agregar_contacto(contacto_request: ContactRequestModel):
    cont = Contacto.create(
        nombre=contacto_request.nombre,
        email=contacto_request.email,
        telefono=contacto_request.telefono
    )
    return (contacto_request)

#Funcion de eliminar
@app.delete("/api/v1/eliminar/{contacto_id}")
async def eliminar_contacto(contacto_id: int):
    cont = Contacto.select().where(Contacto.id == contacto_id).first()
    if cont:
        cont.delete_instance()
        return True, "Contacto eliminado"
    else:
        return HTTPConnectionError(404, "Contacto no encontrado")

#Listar contactos
@app.get("/api/v1/contactos")
def listar_contactos():
    tmp = cargarContactos()
    return tmp



