cantidadTerminos = int(input("Cantidad de términos: "))

anterior = 0
actual = 1

for i in range(cantidadTerminos):
    print(anterior, end=" ")
    siguiente = anterior + actual
    anterior = actual
    actual = siguiente
print()
