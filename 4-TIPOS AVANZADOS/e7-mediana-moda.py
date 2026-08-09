def mediana(lista):
    longitud = len(lista)
    lista.sort()
    if longitud % 2 == 0:
        mitad = longitud // 2
        return (lista[mitad - 1] + lista[mitad]) / 2
    else:
        centro = longitud // 2
        return lista[centro]


def moda(lista):
    moda = {}
    for elemento in lista:
        if elemento in moda:
            moda[elemento] += 1
        else:
            moda[elemento] = 1
    moda_ordenada = sorted(lista, key=lambda x: moda[x], reverse=True)
    valor_maximo = moda[moda_ordenada[0]]
    modas = [llave for llave, valor in moda.items() if valor == valor_maximo]
    return modas


def moda_mediana(lista):
    sol_moda = moda(lista)
    if len(sol_moda) == 1:
        print(f"LA MODA ES {sol_moda[0]}")
    else:
        print(f"LA MODA ES {sol_moda}")
    sol_mediana = mediana(lista)
    print(f"LA MEDIANA ES {sol_mediana}")


datos = [1, 2, 6, 3, 4, 5, 6, 7, 6, 8, 9, 10, 10, 10, 6, 10]

moda_mediana(datos)

# CODIGO PROFESOR


def calcular_mediana(datos):
    lista_ordenada = sorted(datos)
    n = len(lista_ordenada)
    mitad = n // 2
    if n % 2 == 0:
        return (lista_ordenada[mitad - 1] + lista_ordenada[mitad]) / 2
    else:
        return lista_ordenada[mitad]


def calcular_moda(datos):
    frecuencia = {}
    for numero in datos:
        if numero in frecuencia:
            frecuencia[numero] += 1
        else:
            frecuencia[numero] = 1
    return max(frecuencia, key=frecuencia.get)


datos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
mediana = calcular_mediana(datos)
moda = calcular_moda(datos)

print(f"Mediana: {mediana}, Moda: {moda}")
