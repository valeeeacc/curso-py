import random


def numero_aleatorio(desde, hasta):
    return random.randint(desde, hasta)


def lanzar_dado(numero_de_veces):
    if numero_de_veces <= 0:
        return "ERROR"

    cara_1 = 0
    cara_2 = 0
    cara_3 = 0
    cara_4 = 0
    cara_5 = 0
    cara_6 = 0

    for i in range(numero_de_veces):
        lanzamiento = numero_aleatorio(1, 6)
        if lanzamiento == 1:
            cara_1 += 1
        elif lanzamiento == 2:
            cara_2 += 1
        elif lanzamiento == 3:
            cara_3 += 1
        elif lanzamiento == 4:
            cara_4 += 1
        elif lanzamiento == 5:
            cara_5 += 1
        else:
            cara_6 += 1

    porcentaje_cara_1 = (cara_1 / numero_de_veces) * 100
    porcentaje_cara_2 = (cara_2 / numero_de_veces) * 100
    porcentaje_cara_3 = (cara_3 / numero_de_veces) * 100
    porcentaje_cara_4 = (cara_4 / numero_de_veces) * 100
    porcentaje_cara_5 = (cara_5 / numero_de_veces) * 100
    porcentaje_cara_6 = (cara_6 / numero_de_veces) * 100

    return f"""
EL PORCENTAJE DE OCURRENCIA DE CADA CARA EN {numero_de_veces} LANZAMIENTOS ES:
{porcentaje_cara_1:.2f} % PARA LA CARA 1
{porcentaje_cara_2:.2f} % PARA LA CARA 2
{porcentaje_cara_3:.2f} % PARA LA CARA 3
{porcentaje_cara_4:.2f} % PARA LA CARA 4
{porcentaje_cara_5:.2f} % PARA LA CARA 5
{porcentaje_cara_6:.2f} % PARA LA CARA 6
"""


print(lanzar_dado(1000))


# CÓDIGO DEL PROFESOR

""" 

def lanzar_dado(veces):
    frecuencias = {i: 0 for i in range(1, 7)}
    if veces <= 0:
        return "ERROR: EL NUMERO DE LANZAMIENTOS DEBE SER MAYOR A 0"
    for _ in range(veces):
        resultado = random.randint(1, 6)
        frecuencias[resultado] += 1
    for cara, frecuencia in frecuencias.items():
        porcentaje = (frecuencia / veces) * 100
        print(
            f"PORCENTAJE DE VECES QUE SALIÓ LA CARA {cara}: {porcentaje:.2f}%") 
            
"""
