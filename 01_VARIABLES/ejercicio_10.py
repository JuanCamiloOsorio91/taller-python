pesosColombianos = float(input("Pesos colombianos: "))

tasaDolar = 4000
tasaEuro = 4600

dolares = pesosColombianos / tasaDolar
euros = pesosColombianos / tasaEuro

print("Pesos colombianos: $" + str(pesosColombianos))
print("Dólares: $" + "%.2f" % dolares, "USD")
print("Euros: €" + "%.2f" % euros, "EUR")
