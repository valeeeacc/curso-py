primer = {1, 1, 2, 2, 3, 4}
print(primer)  # ELIMINA DUPLICADOS
primer.add(5)  # Python decide dónde almacenar el elemento
primer.remove(1)
print(primer)
primer.add(1)

segundo = [3, 4, 5]
segundo = set(segundo)
print(segundo)

print(primer | segundo)  # UNION
print(primer & segundo)  # INTERSECCION
print(primer ^ segundo)  # DIFERENCIA SIMETRICA
print(primer - segundo)  # DIFERENCIA

# BUSCAR EN SETS
if 5 in segundo:
    print("hola mundo")

# USOS DE SET
# - Eliminar duplicados al instante.
# - Búsquedas ultra rápidas.
# - Operaciones de conjuntos.
