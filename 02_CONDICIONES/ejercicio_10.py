usuarioCorrecto = "admin"
contrasenaCorrecta = "Python123"

usuarioIngresado = input("Usuario: ")
contrasenaIngresada = input("Contraseña: ")

if usuarioIngresado == usuarioCorrecto and contrasenaIngresada == contrasenaCorrecta:
    print("Acceso concedido.")
else:
    print("Acceso denegado.")
