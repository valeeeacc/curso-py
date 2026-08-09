def quitar_espacios(texto):
    texto_limpio = texto.lower()
    return [char for char in texto_limpio if char != " "]


def repeticion_caracteres(texto):
    lista = quitar_espacios(texto)
    no_repetidos = set(lista)
    diccionario = {i: 0 for i in no_repetidos}
    for char in lista:
        diccionario[char] += 1
    return diccionario


def ordenar(elemento):
    return elemento[1]


def ordenar_diccionario(diccionario):
    lista = []
    for llave, valor in diccionario.items():
        elemento_lista = [llave, valor]
        tupla = tuple(elemento_lista)
        lista.append(tupla)
    lista.sort(key=ordenar, reverse=True)
    return lista


def mayor_valor(lista):
    valor_maximo = lista[0][1]
    lista_valor_maximo = [
        elemento for elemento in lista if elemento[1] == valor_maximo]
    return lista_valor_maximo


def imprimir(lista):
    valor_maximo = lista[0][1]
    print(
        f"""LOS CARACTERES QUE MAS SE REPITEN CON {valor_maximo} REPETICIONES SON:""")
    lista_maximos = [
        elemento[0] for elemento in lista]
    for i in lista_maximos:
        print(f"- {i.upper()}")


texto = "ANITA LAVA LA TINA"
imprimir(mayor_valor(ordenar_diccionario(repeticion_caracteres(texto))))
