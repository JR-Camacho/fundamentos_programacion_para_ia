
def saludo(nombre):
    """
    Saluda a un usuario por su nombre.
    """
    print(f"Hola, {nombre}! Bienvenido.")


def validar_usuario(contraseña_valida):
    """
    Esta función valida si la contraseña ingresada por el usuario es correcta.
    """

    contador = 0
    MAXIMOS_PERMITIDOS = 3
    autenticado = False

    while contador <= MAXIMOS_PERMITIDOS or autenticado == False:
        contraseña_ingreso = input("Ingrese su contraseña: ")

        contador += 1

        if contraseña_ingreso == contraseña_valida:
            print("Contraseña valida")
            autenticado = True
            return True

        if contador == MAXIMOS_PERMITIDOS:
            pass
            # Luego de agregare logica
            print("HA LLEGADO AL MAXIMO DE INTENTOS")
            return False
        else:
            print("Intente otra vez".upper())

