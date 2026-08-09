n1 = input("INGRESA PRIMER NUMERO ")
n2 = input("INGRESA SEGUNDO NUMERO ")

n1 = int(n1)
n2 = int(n2)

suma = n1 + n2
resta = n1 - n2
multi = n1 * n2
div = n1 / n2

mensaje = f"""
PARA LOS NÚMEROS {n1} y {n2}
LA SUMA ES {suma}
LA RESTA ES {resta}
LA MULTIPLICACIÓN ES {multi}
LA DIVISIÓN ES {div}
"""
print(mensaje)
