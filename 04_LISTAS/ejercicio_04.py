cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

numeroBuscar = int(input("Número a buscar: "))

encontrado = False
posicion = -1

for i in range(cantidadNumeros):
    if listaNumeros[i] == numeroBuscar and not encontrado:
        encontrado = True
        posicion = i

if encontrado:
    print("El número", numeroBuscar, "se encuentra en la posición", str(posicion) + ".")
else:
    print("El número", numeroBuscar, "no se encuentra en la lista.")
