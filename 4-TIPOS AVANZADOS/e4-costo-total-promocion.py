def aplicar_promocion(compras):
    clientes_con_promocion = [cliente for cliente,
                              monto in compras.items() if monto >= 150]
    diccionario = {}
    costo_promocion = 0
    for cliente in clientes_con_promocion:
        diccionario[cliente] = round(compras[cliente] * 0.10, 2)
        costo_promocion += diccionario[cliente]

    return costo_promocion


compras = {'Cliente1': 200, 'Cliente2': 100, 'Cliente3': 180}
print(aplicar_promocion(compras))
