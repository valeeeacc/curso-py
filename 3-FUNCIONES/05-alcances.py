saludo = "HOLA GLOBAL"


def saludar():
    global saludo  # llamada a variable global
    saludo = "HOLA MUNDO"


def saludar_chanchito():
    saludo = "HOLA CHANCHITO"


print(saludo)  # "HOLA GLOBAL"
saludar()
print(saludo)  # "HOLA MUNDO"
