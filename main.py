import banco


def main():

    cuentas = {}

    while True:
    
        print("Bienvenido, favor de seleccionar una de las siguientes opciones.\n"
              "\n1. Iniciar Sesion"
              "\n2. Crear Cuenta" \
              "\n3. Salir\n")
        
        opcion = input("Ingrese una opción: ")

        if opcion.isdigit() == False:
            print("La opción debe ser numérica, vuevla a intentarlo\n")

        elif opcion == "1":
            numero_cuenta = banco.iniciar_sesion(cuentas)

        elif opcion == "2":
            print(banco.crear_cuenta(cuentas))

        elif opcion == "3":
            print("Adios")
            return


if __name__ == "__main__":

    main()