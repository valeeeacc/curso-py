import random


def lanzar_dados(veces):
    resultados = [0] * 6
    for i in range(veces):
        resultado = random.randint(1, 6)
        resultados[resultado-1] += 1
    if veces == 1:
        print(f"Salió la cara: {resultado}")
    elif veces <= 0:
        return "ERROR: EL NUMERO DE LANZAMIENTOS DEBE SER MAYOR A 0"
    else:
        for i in range(6):
            porcentaje = (resultados[i] / veces) * 100
            print(f"Cara {i + 1}: {porcentaje:.2f}%")


veces = 1000
lanzar_dados(veces)
