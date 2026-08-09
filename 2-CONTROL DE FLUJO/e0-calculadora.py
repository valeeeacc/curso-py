print("""
Bienvenidos a la calculadora
Para salir escribe Salir
Las operaciones son suma, multi, div y resta
""")

num1 = float(input("INGRESA PRIMER NUMERO: "))
operacion = ""

while operacion.lower() != "salir":
    operacion = input("INGRESA OPERACION: ")
    if operacion.lower() == "salir":
        break
    num2 = float(input("INGRESA SEGUNDO NUMERO: "))
    if operacion.lower() == "suma":
        resultado = num1 + num2
        print(f"EL RESULTADO ES: {resultado}")
        num1 = resultado
    elif operacion.lower() == "resta":
        resultado = num1 - num2
        print(f"EL RESULTADO ES: {resultado}")
        num1 = resultado
    elif operacion.lower() == "multi":
        resultado = num1 * num2
        print(f"EL RESULTADO ES: {resultado}")
        num1 = resultado
    elif operacion.lower() == "div":
        resultado = num1 / num2
        print(f"EL RESULTADO ES: {resultado}")
        num1 = resultado
