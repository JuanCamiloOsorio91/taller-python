cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

mayor = listaNumeros[0]
menor = listaNumeros[0]

for numero in listaNumeros:
    if numero > mayor:
        mayor = numero
    if numero < menor:
        menor = numero

print("Mayor:", mayor)
print("Menor:", menor)
