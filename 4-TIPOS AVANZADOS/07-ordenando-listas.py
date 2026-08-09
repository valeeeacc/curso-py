numeros = [5, 2, 1, 3, 4]
print(numeros)

# SORTED()
temporal = sorted(numeros)
print(temporal)  # modifica la lista temporalmente
print(numeros)

temporal_2 = sorted(numeros, reverse=True)
print(temporal_2)
print(numeros)

# SORT()
numeros.sort()  # modifica la lista original
print(numeros)

usuarios = [[4, "Chanchito"], [1, "Felipe"], [5, "Pulga"]]
usuarios.sort()
print(usuarios)

# ORDENAR CON FUNCION NORMAL


def ordena(elemento):
    return elemento[1]


usuarios_2 = [["Chanchito", 4], ["Felipe", 1], ["Pulga", 5]]
usuarios_2.sort(key=ordena)
print(usuarios_2)
usuarios_2.sort(key=ordena, reverse=True)
print(usuarios_2)

# ORDENAR CON FUNCION ANONIMA
usuarios_3 = [["Valeria", 2], ["Ana", 1], ["Cotoñeto", 4], ["Correa", 3]]
usuarios_3.sort(key=lambda el: el[1])
print(usuarios_3)
usuarios_3.sort(key=lambda el: el[1], reverse=True)
print(usuarios_3)


# Traducción directa entre ambos códigos:

# - Argumento (Lo que entra): Lo que va entre los paréntesis del def ordena(elemento):
# es exactamente lo que va después de la palabra lambda y antes de los dos puntos: lambda el:

# - Retorno (Lo que sale): Lo que va después del return en la función normal (return elemento[1])
# es exactamente lo que va después de los dos puntos en la lambda: : el[1]
