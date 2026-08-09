from collections import deque

# LISTAS ---- FIFO ---- FIRST IN FIRST OUT

lista = [1, 2]
fila = deque(lista)
fila.append(3)
fila.append(4)
fila.append(5)
fila.appendleft(0)
print(fila)
fila.pop()
print(fila)
fila.popleft()
print(fila)

fila.popleft()
fila.pop()
fila.popleft()
fila.pop()

if not fila:  # SI DEVUELVE UN RESULTADO FALSY
    print("FILA VACÍA")
