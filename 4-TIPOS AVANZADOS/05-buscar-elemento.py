mascotas = ["Pelusa", "Wolfgang", "Felipe", "Wolfgang", "Copito"]

# número de apariciones de Wolfgang
print(mascotas.count("Wolfgang"))
# primer índice en el que se encuentra Wolfgang
print(mascotas.index("Wolfgang"))

# print(mascotas.index("Chanchito")) --- MARCA ERROR PORQUE NO ESTÁ EN LA LISTA

if "Chanchito" in mascotas:
    print(mascotas.index("Chanchito"))
else:
    print("Chanchito no está en la lista")
