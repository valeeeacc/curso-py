def aplicar_promocion(compras):
    clientes_con_promocion = [cliente for cliente,
                              monto in compras.items() if monto >= 150]
    diccionario = {}
    for cliente in clientes_con_promocion:
        diccionario[cliente] = round(compras[cliente] * 0.90, 2)
    return [clientes_con_promocion, diccionario]


compras = {'Cliente1': 200, 'Cliente2': 100, 'Cliente3': 180}
print(aplicar_promocion(compras))
