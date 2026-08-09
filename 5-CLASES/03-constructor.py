class Perro:
    def __init__(self, nombre, edad):  # CONSTRUCTOR (ESTADO INICIAL DEL OBJETO)
        self.nombre = nombre  # ATRIBUTOS DE INSTANCIA
        self.edad = edad

    def habla(self):
        print(f"{self.nombre} dice: ¡GUAU!")


mi_perro = Perro("CHANCHITO", 1)
mi_perro.habla()
