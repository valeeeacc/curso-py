def es_palindromo(texto):
    palabra = ""
    for i in texto:
        if i != " ":
            palabra = palabra + i
    palabra = palabra.lower()
    palabra_invertida = palabra[::-1]  # variable[inicio: fin: paso]
    return palabra == palabra_invertida


print("aNITa lava LA TINA", es_palindromo("aNITa lava LA TINA"))

# CÓDIGO DEL PROFESOR

""" 

def no_space(texto):
    nuevo_texto = ""
    for char in texto:
        if char != " ":
            nuevo_texto += char
    return nuevo_texto


def reverse(texto):
    texto_invertido = ""
    for char in texto:
        texto_invertido = char + texto_invertido
    return texto_invertido


def es_palindromo(texto):
    texto = no_space(texto)
    texto_invertido = reverse(texto)
    return texto.lower() == texto_invertido.lower()


print(es_palindromo("ANIta lava LA tiNA"))

 """
