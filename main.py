import banco


def main():

    cuentas = {}
    
    print(banco.crear_cuenta(cuentas))
    print(banco.iniciar_sesion(cuentas))

    

if __name__ == "__main__":

    main()