# Las clases abstractas evitan que crees "objetos fantasma" y te obligan a crear
# clases específicas (como Usuario) que sigan las reglas del plano (como Model).

from abc import ABC, abstractmethod
# abc (Abstract Base Classes)
# ABC es la clase base de la que heredaremos
# abstractmethod es un "decorador" que usaremos para marcar las reglas obligatorias


# Convierte en una clase abstracta, ya no se podrán crear objetos directos de ella
class Model(ABC):

    # Debe ser tratado como si fuera un atributo en lugar de una función normal
    @property
    @abstractmethod  # Indica que el método que sigue es obligatorio
    def tabla(self):
        pass

    @abstractmethod
    def guardar(self):
        pass


class Usuario(Model):  # Hereda todo lo de nuestra clase abstracta
    tabla = "Usuario"

    def guardar(self):
        print("guardando usuario")


usuario = Usuario()
usuario.guardar()
