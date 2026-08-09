def calcular_promedio(*numeros):
    suma = 0
    cantidad = 0
    for numero in numeros:
        suma += numero
        cantidad += 1
    if cantidad == 0:
        return "ERROR"
    promedio = suma / cantidad
    return promedio


var = calcular_promedio()
var1 = calcular_promedio(1, 2, 3, 4, 5)
print(var)
print(var1)


# CÓDIGO DEL PROFESOR


""" def calcular_promedio(*numeros):
    if len(numeros) == 0:
        return "ERROR"
    promedio = sum(numeros) / len(numeros)
    return promedio """
