""" acumulado = 0
while True:
    precio = input(
        "Introduce el precio del producto (o 'fin' para terminar): ")
    if precio.lower() == "fin":
        print(f"El total a pagar es: {acumulado:.2f} dólares.")
        break
    acumulado += float(precio)
 """

# EN EL ANTERIOR EL IF IMPRIME Y ROMPE
# EN EL SIGUIENTE EL IF SOLO ROMPE (MEJOR PRÁCTICA)

acumulado = 0
while True:
    precio = input(
        "Introduce el precio del producto (o 'fin' para terminar): ")
    if precio.lower() == "fin":
        break
    acumulado += float(precio)
print(f"El total a pagar es: {acumulado:.2f} dólares.")
