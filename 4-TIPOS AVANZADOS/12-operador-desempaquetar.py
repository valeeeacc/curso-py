lista = [1, 2, 3, 4]

# Sin desempaquetar
print(lista)

# Con desempaquetamiento
print(*lista)

# def n(n1, n2, n3):
# mis_datos = [10, 20, 30]
# n(mis_datos[0], mis_datos[1], mis_datos[2]) --- MAL
# n(*mis_datos) --- BIEN

lista1 = [1, 2, 3, 4]
lista2 = [5, 6]
combinada = ["Hola", *lista1, "mundo", *lista2, "chanchito"]
print(combinada)

# Diccionarios (**)
punto1 = {"x": 19}
punto2 = {"y": 15}
nuevoPunto = {**punto1, **punto2}
print(nuevoPunto)

punto1 = {"x": 19, "y": "15"}
punto2 = {"y": "hola"}
nuevoPunto = {**punto1, **punto2}
print(nuevoPunto)

nuevoPunto = {**punto1, "lala": "hola mundo", **punto2, "z": "mundo"}
print(nuevoPunto)


# Usa * cuando estés construyendo una lista compleja, necesites intercalar
# datos sueltos, o vayas a mezclar listas con tuplas y otros iterables
# (con + debe ser el mismo tipo de dato).
