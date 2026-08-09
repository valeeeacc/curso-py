class Animal:
    def comer(self):
        print("comiendo")


class Perro(Animal):  # HERENCIA
    def pasear(self):
        print("paseando")


class Chanchito(Perro):  # HERENCIA MULTINIVEL
    def programar(self):
        print("programando")


perro = Perro()
perro.pasear()
chanchito = Chanchito()
chanchito.comer()
chanchito.programar()

# NO USAR LA HERENCIA MÁS DE 2 VECES
