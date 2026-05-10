import banco


def main():

    cuentas = {}
    numero_cuenta = None

    while True:
    
        print("Bienvenido, favor de seleccionar una de las siguientes opciones.\n"
              "\n1. Crear Cuenta"
              "\n2. Iniciar Sesión" \
              "\n3. Salir\n")
        
        opcion = input("Ingrese una opción: ")

        if opcion.isdigit() == False:
            print("La opción debe ser numérica, vuevla a intentarlo\n")

        elif opcion == "1":
            print(banco.crear_cuenta(cuentas))

        elif opcion == "2":
            numero_cuenta = banco.iniciar_sesion(cuentas)

            if numero_cuenta is not None:
                while True:

                    print("Menu Bancario\n\n" \
                    "\n1. Ver Saldo" \
                    "\n2. Depositar" \
                    "\n3. Retirar" \
                    "\n4. Transferir" \
                    "\n5. Cerrar Sesión\n")

                    opcion = input("Ingrese una opción: ")

                    if opcion.isdigit() == False:
                        print("La opción debe ser numérica, vuevla a intentarlo\n")

                    elif opcion == "1":
                        print(banco.ver_saldo(cuentas, numero_cuenta))

                    elif opcion == "2":
                        print(banco.depositar(cuentas, numero_cuenta))

                    elif opcion == "3":
                        print(banco.retirar(cuentas, numero_cuenta))

                    elif opcion == "4":
                        print(banco.transferencia(cuentas, numero_cuenta))

                    elif opcion == "5":
                        print("Cerrando sesion")
                        break      

            else:
                print("Numero de cuenta o PIN invalido")

        #esta opcion es solo para pruebas
        # elif opcion == "6":
        #     print(cuentas) 

        elif opcion == "3":
            print("Adios")
            return


if __name__ == "__main__":

    main()