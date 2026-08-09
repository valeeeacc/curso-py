class Perro:
    def __init__(self, nombre):
        self.nombre = nombre

    @property
    def nombre(self):
        print("PASANDO POR GETTER")
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre):
        print("PASANDO POR SETTER")
        if nombre.strip():
            # "Ya pasé por la aduana, ahora guarda esto
            # directamente en __nombre, sin volver a tocar nombre".
            self.__nombre = nombre
        return


perro = Perro("CHOCLO")
print(perro.nombre)

# Si quieres que cualquiera cambie el dato como quiera ---- Variable pública normal.

# Si quieres que se pueda cambiar, pero pasando por una revisión de seguridad ---- Usas @property y @setter.

# Si quieres que nadie lo pueda cambiar nunca ---- Usas solo @property (Getter) y no escribes el Setter.
