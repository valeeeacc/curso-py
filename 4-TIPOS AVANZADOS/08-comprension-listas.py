usuarios = [[4, "Chanchito"], [1, "Felipe"], [5, "Pulga"]]

##### COMPRENSIÓN DE LISTAS #####

# FORMA 1 DE EXTRAER DATOS DE LA LISTA
nombres = []
for usuario in usuarios:
    nombres.append(usuario[1])
print(nombres)

# FORMA 2 (TRANSFORMACION)---MAP
nombres = [usuario[1] for usuario in usuarios]
print(nombres)

# FILTRAR---FILTER
nombres = [usuario for usuario in usuarios if usuario[0] > 2]
print(nombres)

# FILTRAR Y TRANSFORMAR
nombres = [usuario[1] for usuario in usuarios if usuario[0] > 2]
print(nombres)

##### PROGRAMACIÓN FUNCIONAL #####

# FUNCION MAP
nombres = list(map(lambda usuario: usuario[1], usuarios))
print(nombres)

# FUNCION FILTER
nombres = list(filter(lambda usuario: usuario[0] > 2, usuarios))
print(nombres)

# FUNCION MAP Y FILTER
nombres = list(map(lambda usuario: usuario[1], filter(
    lambda usuario: usuario[0] > 2, usuarios)))
print(nombres)
