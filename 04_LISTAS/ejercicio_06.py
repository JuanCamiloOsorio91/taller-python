cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

listaSinRepetidos = []

for numero in listaNumeros:
    estaRepetido = False
    for elemento in listaSinRepetidos:
        if elemento == numero:
            estaRepetido = True
    if not estaRepetido:
        listaSinRepetidos.append(numero)

print("Lista sin elementos repetidos:")
for numero in listaSinRepetidos:
    print(numero)
