numero1 = int(input("Número 1: "))
numero2 = int(input("Número 2: "))
numero3 = int(input("Número 3: "))

numeroMayor = numero1

if numero2 > numeroMayor:
    numeroMayor = numero2

if numero3 > numeroMayor:
    numeroMayor = numero3

print("El número mayor es:", numeroMayor)
