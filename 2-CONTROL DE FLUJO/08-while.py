# EJEMPLO 1

numero = 1
while numero < 100:
    print(numero)
    numero *= 2

# EJEMPLO 2

comando = ""
while comando.lower() != "salir":
    comando = input("$ ")
    print(comando)

# LOOPS INFINITOS

while True:
    comando = input("$ ")
    print(comando)
    if comando.lower() == "salir":
        break
