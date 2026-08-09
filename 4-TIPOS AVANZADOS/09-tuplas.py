numeros = (1, 2, 3) + (4, 5, 6)
print(numeros)

lista = [1, 2]
var = tuple(lista)
print(var)

menos_numeros = numeros[:2]
print(menos_numeros)

primero, segundo, *otros = numeros
print(primero, segundo, otros)

lista_numeros = list(numeros)
print(lista_numeros)
lista_numeros[0] = "lol"
print(lista_numeros)
