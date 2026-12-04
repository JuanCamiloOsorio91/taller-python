palabra = input("Palabra: ")

vocales = "aeiouAEIOUáéíóúÁÉÍÓÚüÜ"
contadorVocales = 0

for letra in palabra:
    if letra in vocales:
        contadorVocales = contadorVocales + 1

print("La palabra contiene", contadorVocales, "vocales.")
