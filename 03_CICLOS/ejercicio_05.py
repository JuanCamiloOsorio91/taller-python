cantidadNotas = int(input("Cantidad de notas: "))

sumaNotas = 0
for i in range(1, cantidadNotas + 1):
    nota = float(input("Nota " + str(i) + ": "))
    sumaNotas = sumaNotas + nota

promedio = sumaNotas / cantidadNotas

print("El promedio de las notas es:", "%.2f" % promedio)
