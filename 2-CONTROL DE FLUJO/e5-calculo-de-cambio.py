total = float(input("Ingrese el total de la cuenta: "))
if total <= 0:
    print("La cuenta debe ser positiva.")
    exit()
pago = float(input("Ingrese el pago del cliente: "))
if total == pago:
    print("El cliente ha pagado el monto exacto. No se requiere cambio.")
elif total < pago:
    cambio = pago - total
    print(
        f"El cliente ha pagado de más. El cambio es {cambio:.2f} dólares.")
else:
    falta = total - pago
    print(f"El cliente ha pagado menos. Faltan {falta:.2f} dólares.")
