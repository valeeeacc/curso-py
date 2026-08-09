def generar_ticket(lista):
    diccionario = {}
    for elemento in lista:
        if elemento["nombre"] in diccionario:
            diccionario[elemento["nombre"]][0] += 1
        else:
            diccionario[elemento["nombre"]] = [1, elemento["precio"]]
    print("--------------------")
    print("TICKET DE COMPRA")
    print("--------------------")
    total = 0
    for llave, valor in diccionario.items():
        total += valor[0] * valor[1]
        print(f"{llave} x {valor[0]} - ${(valor[1] * valor[0]):.2f}")
    print("--------------------")
    print(f"Total: ${total:.2f}")
    print("--------------------")

# PRUEBA


productos = [{'nombre': 'Manzana', 'precio': 0.5},
             {'nombre': 'Manzana', 'precio': 0.5},
             {'nombre': 'Pan', 'precio': 1.0},
             {'nombre': 'Leche', 'precio': 1.5}]

generar_ticket(productos)

# CODIGO PROFESOR
"""
def generar_ticket(productos):
    contador_productos = {}
    total = 0
    
    for producto in productos:
        nombre = producto['nombre']
        if nombre in contador_productos:
            contador_productos[nombre]['cantidad'] += 1
        else:
            contador_productos[nombre] = {'precio': producto['precio'], 'cantidad': 1}
            
    print("--------------------")
    print("Ticket de compra:")
    print("--------------------")
    for nombre, info in contador_productos.items():
        precio = info['precio']
        cantidad = info['cantidad']
        subtotal = precio * cantidad
        total += subtotal
        print(f"{nombre} x{cantidad} - ${subtotal:.2f}")
        
    print("--------------------")
    print(f"Total: ${total:.2f}")
    print("--------------------")

    """
