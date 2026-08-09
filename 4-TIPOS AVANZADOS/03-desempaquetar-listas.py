numeros = [1, 2, 3]

""" 
FEO!!!!
primero = numeros[0]
segundo = numeros[1]
tercero = numeros[2]
"""
primero, segundo, tercero = numeros
print(primero, segundo, tercero)

primero, *otros = numeros
print(primero, otros)

numeros1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
primero, *otros, ultimo = numeros1
print(primero, otros, ultimo)

primero, segundo, *otros, penultimo, ultimo = numeros1
print(segundo, penultimo, otros)
