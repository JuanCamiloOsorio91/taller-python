cantidadProductos = int(input("Cantidad de productos: "))
listaCompras = []

for i in range(cantidadProductos):
    producto = input("Producto " + str(i + 1) + ": ")
    listaCompras.append(producto)

print("Lista de compras:")
contador = 1
for producto in listaCompras:
    print(str(contador) + ". " + producto)
    contador = contador + 1
