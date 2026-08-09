punto = {"x": 25, "y": 50}
print(punto)
print(punto["x"])
print(punto["y"])

# AGREGAR ELEMENTOS
punto["z"] = 45
print(punto)

# print(punto["lala"]) --- ERROR

if "lala" in punto:
    print(punto["lala"])

# lo mismo que punto[] pero sin marcar error
print(punto.get("x"))
print(punto.get("lala"))

# ELIMINAR ELEMENTOS
del punto["x"]
print(punto)
# COMO FUNCION
del (punto["y"])
print(punto)

punto["x"] = 25

print(punto)


for valor in punto:  # SOLO DA LLAVES POR DEFECTO
    print(valor)

for valor in punto.items():
    print(valor)

for llave, valor in punto.items():
    print(llave, valor)

for valor in punto.values():
    print(valor)


usuarios = [{"id": 1, "nombre": "Chanchito"},
            {"id": 2, "nombre": "Feliz"},
            {"id": 3, "nombre": "Nicolas"},
            {"id": 4, "nombre": "Felipe"}]

for usuario in usuarios:
    print(usuario["nombre"])
