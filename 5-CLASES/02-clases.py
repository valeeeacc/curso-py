# PARA LAS CLASES USAMOS "PascalCase" O "UpperCamelCase"
class Perro:
    def habla(self):  # MÉTODO NO FUNCIÓN (SIEMPRE RECIBE EL ARGUMENTO "SELF")
        print("¡GUAU!")


mi_perro = Perro()  # CREACIÓN DE OBJETO
mi_perro.habla()
print(isinstance(mi_perro, Perro))
