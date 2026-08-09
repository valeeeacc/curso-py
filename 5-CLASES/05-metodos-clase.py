class Perro:
    patas = 4

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @classmethod
    def habla(cls):
        print("GUAU")

    @classmethod  # PATRÓN DE DISEÑO
    def factory(cls):
        return cls("CHANCHITO", 4)


Perro.habla()
perro1 = Perro("CHANCHITO FELIZ", 1)
perro2 = Perro("FELIPE", 3)
perro3 = Perro.factory()
print(perro3.edad, perro3.nombre)
perro3.habla()
