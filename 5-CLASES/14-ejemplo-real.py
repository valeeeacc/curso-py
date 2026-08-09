# Creamos una clase "padre" (Model) que sabe cómo hacer el CRUD (Create, Read, Update, Delete).
# Luego, creamos clases "hijas" que heredan sin tener que reescribir el código.
class Model:
    tabla = False  # obliga a que cualquier clase "hija" defina su propio nombre de tabla

    def __init__(self):
        if not self.tabla:
            print("Error, tienes que definir una tabla")

    def guardar(self):
        print(f"Guardando {self.tabla} en BBDD")

    # No necesitas tener a un usuario específico en tus manos para buscarlo.
    @classmethod
    def buscar_por_id(cls, _id):
        print(f"buscando por id {_id} en la tabla {cls.tabla}")


class Usuario(Model):  # HERENCIA
    tabla = "Usuario"  # Cambia el False de Model por su nombre "Usuario"


usuario = Usuario()
usuario.guardar()
# Aunque Python te permita hacer usuario.buscar_por_id(123), evita hacerlo porque es confuso de leer.
Usuario.buscar_por_id(123)
