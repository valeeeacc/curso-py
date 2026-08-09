def a_segundos(tiempo, unidad_actual):
    if unidad_actual.lower() == "segundo":
        return tiempo
    elif unidad_actual.lower() == "minuto":
        return tiempo * 60
    elif unidad_actual.lower() == "hora":
        return tiempo * 3600
    elif unidad_actual.lower() == "dia":
        return tiempo * 86400
    elif unidad_actual.lower() == "mes":
        return tiempo * 2592000
    elif unidad_actual.lower() == "año":
        return tiempo * 31536000
    else:
        return "ERROR"


def de_segundos(tiempo_segundos, unidad_futura):
    if unidad_futura.lower() == "segundo":
        return tiempo_segundos
    elif unidad_futura.lower() == "minuto":
        return tiempo_segundos / 60
    elif unidad_futura.lower() == "hora":
        return tiempo_segundos / 3600
    elif unidad_futura.lower() == "dia":
        return tiempo_segundos / 86400
    elif unidad_futura.lower() == "mes":
        return tiempo_segundos / 2592000
    elif unidad_futura.lower() == "año":
        return tiempo_segundos / 31536000
    else:
        return "ERROR"


def convertir_tiempo(tiempo, unidad_actual, unidad_futura):
    segundos_unidad_actual = a_segundos(tiempo, unidad_actual)
    if segundos_unidad_actual == "ERROR":
        return "UNIDAD NO VÁLIDA"
    cantidad_unidad_futura = de_segundos(segundos_unidad_actual, unidad_futura)
    return f"{tiempo} {unidad_actual}(s) son {cantidad_unidad_futura} {unidad_futura}(s)"


print(convertir_tiempo(2, "hora", "minuto"))
