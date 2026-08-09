class Caminador:
    def caminar(self):
        print("caminando")


class Volador:
    def volar(self):
        print("volando")


class Nadador:
    def nadar(self):
        print("nadando")

# USAR HERENCIA MULTIPLE DE FORMA PRECISA


class PezVolador(Volador, Nadador):
    pass


class Pato(Volador, Nadador, Caminador):
    pass


""" 
class Animal:
    def comer(self):
        print("comiendo")


class Perro(Animal):
    def pasear(self):
        print("paseando")


class Chanchito(Perro, Animal): # HERENCIA MÚLTIPLE (se lee de izquierda a derecha)
    def programar(self):
        print("programando") 
"""
