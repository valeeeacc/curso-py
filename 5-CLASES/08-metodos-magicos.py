class Perro:
    # ESTE ES UN METODO MAGICO QUE SE EJECUTA CUANDO CREAMOS UN OBJETO
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __del__(self):
        print(f"CHAO PERRO")

    def __str__(self):
        return f"Clase Perro: {self.nombre}"

    def habla(self):
        print(f"{self.nombre} dice: GUAU!")


perro = Perro("CHANCHITO", 7)
print(perro)
texto = str(perro)
print(texto)
del perro

# DOCUMENTACION DE MAGIC METHODS PYTHON
# https://rszalski.github.io/magicmethods/
