primer_nombre = input("PRIMER NOMBRE: ").strip().capitalize()
segundo_nombre = input("SEGUNDO NOMBRE (OPCIONAL): ").strip().capitalize()
primer_apellido = input("PRIMER APELLIDO: ").strip().capitalize()
segundo_apellido = input("SEGUNDO APELLIDO (OPCIONAL): ").strip().capitalize()
nombre_completo = f"{primer_nombre} {segundo_nombre} {primer_apellido} {segundo_apellido}".replace(
    "  ", " ")
print(nombre_completo)
