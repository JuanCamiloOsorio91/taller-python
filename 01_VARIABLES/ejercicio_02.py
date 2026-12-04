temperaturaCelsius = float(input("Temperatura en Celsius: "))

temperaturaFahrenheit = (temperaturaCelsius * 9 / 5) + 32
temperaturaKelvin = temperaturaCelsius + 273.15

print("Temperatura en Celsius: " + str(temperaturaCelsius) + "°C")
print("Temperatura en Fahrenheit: " + str(temperaturaFahrenheit) + "°F")
print("Temperatura en Kelvin: " + str(temperaturaKelvin) + " K")
