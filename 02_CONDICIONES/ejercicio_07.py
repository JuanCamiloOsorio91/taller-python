numero1 = float(input("Número 1: "))
numero2 = float(input("Número 2: "))

print("Opciones:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

operacion = int(input("Operación: "))

if operacion == 1:
    resultado = numero1 + numero2
    print("Resultado:", resultado)
elif operacion == 2:
    resultado = numero1 - numero2
    print("Resultado:", resultado)
elif operacion == 3:
    resultado = numero1 * numero2
    print("Resultado:", resultado)
elif operacion == 4:
    if numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("Error: No se puede dividir entre cero.")
else:
    print("Operación no válida.")
