precioOriginal = float(input("Precio: "))
porcentajeDescuento = float(input("Descuento: "))

descuentoAplicado = precioOriginal * (porcentajeDescuento / 100)
precioFinal = precioOriginal - descuentoAplicado

print("Precio original: $" + str(precioOriginal))
print("Descuento aplicado: $" + str(descuentoAplicado))
print("Precio final: $" + str(precioFinal))
