# El operador ternario es simplemente un atajo para
# escribir una estructura condicional if-else en una sola línea.

# Evítalo si tienes lógica compleja, si intentas "anidar" varios ternarios.

# ALTERNATIVA 1

""""
edad = int(input("EDAD: "))
if edad > 17:
    mensaje = "ES MAYOR"
else:
    mensaje = "ES MENOR"
print(mensaje)
"""

# ALTERNATIVA 2

edad = int(input("EDAD: "))
mensaje = "ES MAYOR" if edad > 17 else "ES MENOR"
print(mensaje)
