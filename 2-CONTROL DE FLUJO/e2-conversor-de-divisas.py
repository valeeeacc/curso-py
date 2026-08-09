cantidad = ""
while cantidad == "":
    cantidad = input("INGRESA CANTIDAD: ")
cantidad = float(cantidad)

tasa_USD_a_EUR = 0.95
tasa_USD_a_MXN = 20.28
tasa_EUR_a_MXN = 21.36

divisa = input("INGRESA DIVISA ('USD', 'EUR', 'MXN'): ")
while divisa.upper() not in ["USD", "EUR", "MXN"]:
    divisa = input("DIVISA NO VALIDA, INGRESA DIVISA ('USD', 'EUR', 'MXN'): ")

if divisa.upper() == "USD":
    mxn = cantidad * tasa_USD_a_MXN
    eur = cantidad * tasa_USD_a_EUR
    print(f"{mxn:.2f} MXN, {eur:.2f} EUR")
elif divisa.upper() == "EUR":
    mxn = cantidad * tasa_EUR_a_MXN
    usd = cantidad / tasa_USD_a_EUR
    print(f"{mxn:.2f} MXN, {usd:.2f} USD")
else:
    usd = cantidad / tasa_USD_a_MXN
    eur = cantidad / tasa_EUR_a_MXN
    print(f"{usd:.2f} USD, {eur:.2f} EUR")


# INTENTO, PERO PUEDE MEJORAR

""" if divisa.upper() == "USD":
    mxn = cantidad * 20.28
    eur = cantidad * 0.95
    print(f"{mxn:.2f} MXN, {eur:.2f} EUR")
elif divisa.upper() == "EUR":
    mxn = cantidad * 21.36
    usd = cantidad / 0.95
    print(f"{mxn:.2f} MXN, {usd:.2f} USD")
else:
    usd = cantidad / 20.28
    eur = cantidad / 21.36
    print(f"{usd:.2f} USD, {eur:.2f} EUR") """
