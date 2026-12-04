cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

mayor = listaNumeros[0]
for numero in listaNumeros:
    if numero > mayor:
        mayor = numero

segundoMayor = None
for numero in listaNumeros:
    if numero != mayor:
        if segundoMayor is None or numero > segundoMayor:
            segundoMayor = numero

if segundoMayor is not None:
    print("El segundo número mayor es:", segundoMayor)
else:
    print("No existe un segundo número mayor.")
