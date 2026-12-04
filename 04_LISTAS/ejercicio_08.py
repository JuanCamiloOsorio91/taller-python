cantidadElementos = int(input("Cantidad de elementos: "))
lista1 = []
lista2 = []

print("Lista 1:")
for i in range(cantidadElementos):
    numero = int(input("Elemento " + str(i + 1) + ": "))
    lista1.append(numero)

print("Lista 2:")
for i in range(cantidadElementos):
    numero = int(input("Elemento " + str(i + 1) + ": "))
    lista2.append(numero)

listaCombinada = []

for numero in lista1:
    listaCombinada.append(numero)

for numero in lista2:
    listaCombinada.append(numero)

print("Lista combinada:")
for numero in listaCombinada:
    print(numero)
