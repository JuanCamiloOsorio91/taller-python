numeroA = int(input("Número A: "))
numeroB = int(input("Número B: "))

auxiliar = numeroA
numeroA = numeroB
numeroB = auxiliar

print("Después del intercambio:")
print("Número A:", numeroA)
print("Número B:", numeroB)
