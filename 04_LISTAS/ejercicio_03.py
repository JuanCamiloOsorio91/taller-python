cantidadNumeros = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidadNumeros):
    numero = int(input("Número " + str(i + 1) + ": "))
    listaNumeros.append(numero)

cantidadPares = 0
cantidadImpares = 0

for numero in listaNumeros:
    if numero % 2 == 0:
        cantidadPares = cantidadPares + 1
    else:
        cantidadImpares = cantidadImpares + 1

print("Pares:", cantidadPares)
print("Impares:", cantidadImpares)
