from pydantic import *

class ContactRequestModel(BaseModel):
    nombre: str
    email: str
    telefono: str

class ContactResponseModel(ContactRequestModel):
    id: int

    