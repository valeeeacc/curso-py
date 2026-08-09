buscar = int(input("INGRESA UN NÚMERO ENTERO: "))

for numero in range(5):
    print(numero)
    if numero == buscar:
        print("ENCONTRADO")
        break
else:
    print("NO ENCONTRADO")


# ITERABLES
# -TUPLAS
# -LISTAS
# -STRINGS

for char in "ULTIMATE PYTHON":
    print(char)
