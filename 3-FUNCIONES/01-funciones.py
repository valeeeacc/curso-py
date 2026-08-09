# ARGUMENTOS SON OBLIGATORIOS

""" def hola(nombre, apellido):
    print("HOLA MUNDO")
    print(f"BIENVENIDO {nombre} {apellido}")


hola("PEPITA PEPITA", "BANANA BANANA")
hola("VALERIA", "CORREA") """

# ARGUMENTOS SON OPCIONALES
# apellido = "" -------- VALOR POR DEFECTO


def hola(nombre, apellido=""):
    print("HOLA MUNDO")
    print(f"BIENVENIDO {nombre} {apellido}")


hola("PEPITA PEPITA")
hola("DANIELA", "CORREA")

# ARGUMENTOS NOMBRADOS
# ASIGNAS UN VALOR A CADA VARIABLE EN EL ORDEN QUE SEA (A TODAS)

hola(apellido="CORREA", nombre="VALERIA")
