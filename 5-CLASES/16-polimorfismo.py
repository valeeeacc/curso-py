from abc import ABC, abstractmethod


class Model(ABC):
    @abstractmethod
    def guardar(self):
        pass


class Usuario(Model):
    def guardar(self):
        print("GUARDANDO EN BBDD")


class Sesion(Model):
    def guardar(self):
        print("GUARDANDO EN ARCHIVO")


def guardar(entidades):
    for entidad in entidades:
        entidad.guardar()


usuario = Usuario()
sesion = Sesion()
guardar([usuario, sesion])

# DUCK TYPING
# El tipo de un objeto no importa, sino los métodos y propiedades que tiene;
# si camina como pato y nada como pato, Python lo trata como un pato.
