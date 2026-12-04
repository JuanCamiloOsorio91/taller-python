nombreEmpleado = input("Nombre: ")
horasTrabajadas = int(input("Horas trabajadas: "))
valorHora = int(input("Valor por hora: "))

salarioTotal = horasTrabajadas * valorHora

print("Empleado:", nombreEmpleado)
print("Horas trabajadas:", horasTrabajadas)
print("Valor por hora: $" + str(valorHora))
print("Salario total: $" + str(salarioTotal))
