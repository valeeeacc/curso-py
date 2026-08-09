mascotas = ["Wolfgang", "Pelusa", "Pulga", "Copito"]

for mascota in mascotas:
    print(mascota)

for indice, mascota in enumerate(mascotas):
    print(indice, mascota)

for indice, mascota in enumerate(mascotas):
    print(indice)

for indice, mascota in enumerate(mascotas):
    print(mascota)

for mascota in enumerate(mascotas):
    print(mascota)


""" 
enumerate() toma un iterable como argumento y devuelve un objeto generador 
que produce tuplas de dos elementos en cada iteración: (índice, elemento).

enumerate(iterable, start=0) 

"""
