mascotas = ["Wolfgang", "Pelusa", "Pulga", "Felipe", "Pulga", "Copito"]
print(mascotas)

mascotas.insert(1, "Melvin")
print(mascotas)

mascotas.append("Chanchito")
print(mascotas)

mascotas.remove("Pulga")  # BORRA LA PRIMERA APARICIÓN
print(mascotas)

mascotas.pop()
print(mascotas)
mascotas.pop(1)
print(mascotas)

del mascotas[0]
print(mascotas)

mascotas.clear()
print(mascotas)
