print("MOSTRAR EL DICCIONARIO")


def get_product(**datos):
    print(datos)


get_product(name="licuadora", id="01")

print("\nMOSTRAR VALOR DE LA VARIABLE")


def get_product1(**datos):
    print(datos["name"], datos["id"])


get_product1(name="estufa", id="02")

print("\nMOSTRAR VARIABLE Y VALOR")


def get_product2(**datos):
    for i, j in datos.items():
        print(f"{i}: {j}")


get_product2(name="lavadora", id="03")


"""
FUNCIONES ÚTILES

.keys(): Es como leer solo las pestañas. Sabes qué carpetas hay, pero no ves su contenido.

.values(): Es como sacar solo los documentos e ignorar las carpetas. Tienes la información, 
pero ya no sabes a qué nombre pertenecía cada hoja.

.items(): Es sacar la carpeta completa. Python te entrega un paquete (una tupla) que contiene 
la pestaña (llave) y su documento (valor) emparejados. 

"""
