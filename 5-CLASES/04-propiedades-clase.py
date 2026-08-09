class Perro:
    patas = 4  # ---- ATRIBUTO DE CLASE

    def __init__(self, nombre, edad):  # ---- ATRIBUTOS DE INSTANCIA
        self.nombre = nombre
        self.edad = edad

    def habla(self):
        print(f"{self.nombre} dice: ¡GUAU!")


Perro.patas = 3
mi_perro = Perro("Chanchito", 1)
mi_perro.patas = 5
mi_perro2 = Perro("Felipe", 1)
print(Perro.patas)
print(mi_perro.patas)
