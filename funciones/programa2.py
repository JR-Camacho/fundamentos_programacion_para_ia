# Saludar a usuario que se acaba de autenticar en un sistema

from funciones.funciones import saludo, validar_usuario

usuario_logueado = input("Ingrese su nombre de usuario: ")

CONTRASEÑA_VALIDA = "1234"

is_valid_user = validar_usuario(CONTRASEÑA_VALIDA) #True or False

if is_valid_user == True:
    saludo(usuario_logueado)
else:
    print("Usuario no autenticado. No se puede saludar.")


