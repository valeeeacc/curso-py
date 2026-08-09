# and, or, not

gas = True
encendido = False
edad = 18

if gas and (encendido or edad > 17):
    print("PUEDES AVANZAR")

# En operaciones lógicas ('and', 'or'), Python evalúa de izquierda a derecha
# y se detiene (hace cortocircuito) en el momento exacto en que ya conoce el resultado final,
# ignorando por completo el resto del código a la derecha.
