from peewee import *

dbLite = SqliteDatabase('contacts.db')

class Contacto(Model):
    nombre = CharField(max_length=75)
    telefono = CharField(max_length=15)
    email = CharField(max_length=100)

    class Meta:
        database = dbLite
        table_name = 'contactos'

dbLite.connect()

def cargarContactos():
    contactos = []
    for cont in Contacto.select().dicts():
        contactos.append(cont)
    return contactos


