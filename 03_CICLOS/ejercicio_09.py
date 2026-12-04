numero = int(input("Número: "))

if numero <= 1:
    esPrimo = False
else:
    esPrimo = True
    for i in range(2, numero):
        if numero % i == 0:
            esPrimo = False

if esPrimo:
    print("El número", numero, "es primo.")
else:
    print("El número", numero, "no es primo.")
