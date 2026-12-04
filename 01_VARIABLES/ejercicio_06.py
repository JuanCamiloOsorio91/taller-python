segundosTotales = int(input("Segundos: "))

horas = segundosTotales // 3600
residuo = segundosTotales % 3600
minutos = residuo // 60
segundosRestantes = residuo % 60

print(segundosTotales, "segundos equivalen a:")
print(horas, "hora(s)")
print(minutos, "minuto(s)")
print(segundosRestantes, "segundo(s)")
