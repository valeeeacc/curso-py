celsius = float(input(
    "Ingrese una temperatura en grados Celsius (puede ser un número entero o decimal): "))
fahrenheit = celsius * 9/5 + 32
kelvin = celsius + 273.15
mensaje = f"""
1.Temperatura en grados Celsius: {celsius:.2f} °C
2.Temperatura en grados Fahrenheit: {fahrenheit:.2f} °F
3.Temperatura en grados Kelvin: {kelvin:.2f} K 
"""
print(mensaje)

# :.nf reducir a n decimales
