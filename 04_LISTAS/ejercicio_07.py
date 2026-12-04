cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

for i in range(cantidadNumeros):
    for j in range(0, cantidadNumeros - i - 1):
        if listaNumeros[j] > listaNumeros[j + 1]:
            auxiliar = listaNumeros[j]
            listaNumeros[j] = listaNumeros[j + 1]
            listaNumeros[j + 1] = auxiliar

print("Lista ordenada:")
for numero in listaNumeros:
    print(numero)
