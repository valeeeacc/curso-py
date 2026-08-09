nombre = input("INGRESA PRIMER NOMBRE: ").strip().capitalize()
while not nombre:
    nombre = input(
        "NO INGRESASTE TU PRIMER NOMBRE. PUEDES SALIR DEL PROGRAMA CON 'SALIR' O INGRESAR TU NOMBRE: ").strip().capitalize()
if nombre.lower() == "salir":
    print("SALISTE")
    exit()

segundo_nombre = input(
    "INGRESA SEGUNDO NOMBRE (OPCIONAL): ").strip().capitalize()
if segundo_nombre.lower() == "salir":
    print("SALISTE")
    exit()
elif segundo_nombre != "":
    nombre_completo = f"{nombre} {segundo_nombre}"
else:
    nombre_completo = nombre

primer_apellido = input("INGRESA PRIMER APELLIDO: ").strip().capitalize()
while not primer_apellido:
    primer_apellido = input(
        "NO INGRESASTE TU PRIMER APELLIDO. PUEDES SALIR DEL PROGRAMA CON 'SALIR' O INGRESAR TU APELLIDO: ").strip().capitalize()
if primer_apellido.lower() == "salir":
    print("SALISTE")
    exit()
nombre_completo = f"{nombre_completo} {primer_apellido}"

segundo_apellido = input(
    "INGRESA SEGUNDO APELLIDO (OPCIONAL): ").strip().capitalize()
if segundo_apellido.lower() == "salir":
    print("SALISTE")
    exit()
elif segundo_apellido != "":
    nombre_completo = f"{nombre_completo} {segundo_apellido}"

print(nombre_completo)
