print("""
Bienvenidos a la calculadora
Para salir escribe Salir
Las operaciones son suma, multi, div y resta
""")

resultado = ""
while True:
    if resultado == "":
        resultado = input("INGRESA UN NUMERO: ")
        if resultado.lower() == "salir":
            break
    operacion = input("INGRESA OPERACION: ")
    if operacion.lower() == "salir":
        break
    num2 = input("INGRESA OTRO NUMERO: ")
    if num2.lower() == "salir":
        break
    resultado = float(resultado)
    num2 = float(num2)

    if operacion.lower() == "suma":
        resultado += num2
    elif operacion.lower() == "resta":
        resultado -= num2
    elif operacion.lower() == "multi":
        resultado *= num2
    elif operacion.lower() == "div":
        resultado /= num2
    else:
        print("OPERACIÓN NO VÁLIDA")
    print(f"EL RESULTADO ES: {resultado}")
