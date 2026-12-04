valorCompra = float(input("Valor de la compra: "))

if valorCompra > 500000:
    descuento = valorCompra * 0.10
else:
    descuento = 0

totalPagar = valorCompra - descuento

print("Descuento: $" + str(descuento))
print("Total a pagar: $" + str(totalPagar))
