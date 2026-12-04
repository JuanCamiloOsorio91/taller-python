cantidadPalabras = int(input("Cantidad de palabras: "))
listaPalabras = []

for i in range(cantidadPalabras):
    palabra = input("Palabra " + str(i + 1) + ": ")
    listaPalabras.append(palabra)

listaInvertida = []
indice = cantidadPalabras - 1

while indice >= 0:
    listaInvertida.append(listaPalabras[indice])
    indice = indice - 1

print("Lista invertida:")
for palabra in listaInvertida:
    print(palabra)
