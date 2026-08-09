class Ave:
    def __init__(self):  # constructor del padre
        self.volador = True

    def vuela(self):
        print("vuela ave")


class Pato(Ave):
    def __init__(self):
        # super() llama al constructor del padre para no perder la propiedad 'volador'
        super().__init__()
        # Propiedad exclusiva de la clase hija
        self.nada = True

    def vuela(self):
        print("vuela pato")
        # super().vuela() llama y ejecuta también el método original del padre
        super().vuela()


pato = Pato()
pato.vuela()
print(pato.nada, pato.volador)
