def descuento(total_cuenta, porcentaje_descuento):
    descuento = (porcentaje_descuento/100) * total_cuenta
    total_con_descuento = total_cuenta - descuento
    return total_con_descuento


total = float(input("INGRESA TOTAL: "))
desc = float(input("INGRESA DESCUENTO (%): "))
print(f"EL TOTAL CON DESCUENTO ES: {descuento(total, desc)}")
