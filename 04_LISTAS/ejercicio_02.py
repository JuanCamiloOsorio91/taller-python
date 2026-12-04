cantidadCalificaciones = int(input("Cantidad de calificaciones: "))
listaCalificaciones = []

for i in range(cantidadCalificaciones):
    calificacion = float(input("Calificación " + str(i + 1) + ": "))
    listaCalificaciones.append(calificacion)

sumaCalificaciones = 0
for calificacion in listaCalificaciones:
    sumaCalificaciones = sumaCalificaciones + calificacion

promedio = sumaCalificaciones / cantidadCalificaciones

print("Promedio:", "%.2f" % promedio)
