# ATRIBUTOS PRIVADOS


class Perro:
    def __init__(self, nombre, edad):
        self.__nombre = nombre  # PROPIEDAD PRIVADA, NO PUEDE SER MODIFICADA
        self.edad = edad

    def get_nombre(self):  # MOSTRAR NOMBRE SIN PODER HACER MODIFICACIONES
        return self.__nombre

    def set_nombre(self, nombre):  # CAMBIAR LA PROPIEDAD PRIVADA (SIRVE PARA PONER CONDICIONES)
        self.__nombre = nombre

    def habla(self):
        print(f"{self.__nombre} dice: GUAU")

    @classmethod
    def factory(cls):
        return cls("CHANCHITO FELIZ", 4)


perro1 = Perro.factory()
perro1.habla()
print(perro1.__dict__)  # VER PROPIEDADES DE LA INSTANCIA
# PODEMOS ACCEDER A LAS PROPIEDADES PRIVADAS DE LOS OBJETOS
print(perro1._Perro__nombre)


# METODOS PRIVADOS


class Perro1:
    def __init__(self, nombre):
        self.__nombre = nombre

    # MÉTODO PRIVADO
    def __ladrar_fuerte(self):
        return "¡GUAU GUAU GUAU!"

    # MÉTODO PÚBLICO que usa el método privado
    def asustar_ladron(self):
        print(f"{self.__nombre} se enoja y hace: {self.__ladrar_fuerte()}")


mi_perro = Perro1("Felipe")

# FORMA CORRECTA: Llamar al método público
mi_perro.asustar_ladron()
# Salida: Felipe se enoja y hace: ¡GUAU GUAU GUAU!

# FORMA INCORRECTA (Dará error):
# mi_perro.__ladrar_fuerte()

# HACIENDO TRAMPA (Name Mangling):
print(mi_perro._Perro1__ladrar_fuerte())
