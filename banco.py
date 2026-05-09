import random
import os
import subprocess

def limpiar_pantalla():
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run(comando, shell = True)

def mensaje(cuentas, numero_cuenta):
    print("=========================")
    print(f"Bienvenido {cuentas[numero_cuenta]["Nombre"]} {cuentas[numero_cuenta]["Apellido"]}")
    print("=========================")

def generar_cuenta(cuentas, prefix, informacion_cuenta):
     """Función para generar las cuentas de banco"""

     cuenta_generada = prefix + str(random.randint(100000, 800000))
     if prefix == "00":
        informacion_cuenta["Tipo de Cuenta"] = "Cuenta de Cheque"

     if prefix == "11":
          informacion_cuenta["Tipo de Cuenta"] = "Cuenta de Ahorro"

    # valida que la cuenta generada no exista en el diccionario, de existir sigue generando cuentas hasta que encuentra una que no exista
     while cuenta_generada in cuentas:
          cuenta_generada = prefix + str(random.randint(100000, 800000))

     cuentas[cuenta_generada] = informacion_cuenta

     return cuenta_generada, informacion_cuenta
       
def crear_cuenta(cuentas):
    """Función para crear cuenta bancaria"""
    
    #Información de la persona
    print("Bienvenido! siga las instrucciones para crear una cuenta de banco\n")
    #Loop y condición para validar que el usuario no ingrese numeros en la información del nombre y apellido
    while True:
        nombre = input("Ingrese su nombre: ").lower()
        apellido = input("Ingrese su apellido: ").lower()
        if nombre.isdigit() == True or apellido.isdigit() == True:
            print("El Nombre y Apellido no debe contener numeros\n")

        else:
            break

    informacion_cuenta = {"Nombre" : nombre.title(), "Apellido" : apellido.title(), "Saldo": 0.00}


    #Loop para ingresar pin, valida que el pin sea numérico, no esté en blanco y que sea mayor de 4 y menor de 6 digitos
    while True:
        pin = input("Ingrese un Pin de seguridad de 4 a 6 digitos: ")

        if  len(pin) < 4 or len(pin) > 6 or pin.isdigit() == False:
             print("El PIN debe ser entre 4 y 6 dígitos, el pin no debe estar en blanco ni debe contener caracteres.")

        else:
            informacion_cuenta["PIN"] = pin
            break

    limpiar_pantalla()

    #condición 1 para crear cuenta de cheques
    while True:
        opcion = input(f"Bienvenido {nombre.title()} {apellido.title()}\n¿Que tipo de cuenta desea abrir?\n1. Cuenta de Cheques.\n2. Cuenta de Ahorros\nElije una opción: ")
        if opcion == "1":
            gen_cuen = generar_cuenta(cuentas, "00", informacion_cuenta)
            return gen_cuen
            

    #condicion 2 para crear cuenta de ahorros
        elif opcion == "2":
            gen_cuen = generar_cuenta(cuentas, "11", informacion_cuenta)
            return gen_cuen
            
    
    #Mensaje indicando que debe seleccionar la opcion 1 o 2
        else:
            print("Opción Incorrecta, elija 1 o 2\n")

def iniciar_sesion(cuentas):
    """Función para iniciar session"""
    print("Para iniciar sesion debe ingresar su numero de cuenta y PIN\n")

    intentos = 0 #inicializacion de la variable

    #Loop que pide ingresar el numero de cuenta, muestra mensaje que la cuenta no existe o está incorrecta    
    while intentos < 3:

        numero_cuenta = input("Numero de Cuenta: ")

        if numero_cuenta.isdigit() == False:
            print("El numero de cuenta debe ser numérico")

        #Una vez la cuenta pide ingresar PIN de seguridad
        elif numero_cuenta in cuentas:
            
            intentos = 0
            
            while intentos < 3:

                pin = input("Ingrese el PIN: ")

                if pin.isdigit() == False:
                    print("El PIN debe ser numérico")

                elif cuentas[numero_cuenta]["PIN"] == pin:
                    limpiar_pantalla()
                    mensaje(cuentas,numero_cuenta)                 
                    return ver_saldo(cuentas, numero_cuenta)
                
                else:
                    print("Pin incorrecto, vuelva a intentarlo")
                    intentos += 1

            if intentos == 3:
                return "La cuenta ha sido bloqueada"

        else:
            print("El numero de cuenta no existe o es incorrecto")
            intentos += 1

    return "ingreso incorrectamente la cuenta 3 veces, cerrando sesion"


def ver_saldo(cuentas, numero_cuenta):
    """Función para retornar mensake con la información del saldo"""

    return f"{cuentas[numero_cuenta]["Nombre"]} {cuentas[numero_cuenta]["Apellido"]} en su {cuentas[numero_cuenta]["Tipo de Cuenta"]} tiene un saldo de ${cuentas[numero_cuenta]["Saldo"]}"
            
def depositar(cuentas, numero_cuenta):
    """Función para depositar dinero"""

    depositar = float(input("¿Ingrese la cantidad a depositar?"))

    if depositar <= 0:
        print("La cantidad a depositar debe ser mayor a 0")

    else:
        cuentas[numero_cuenta]["Saldo"] = depositar

        return f"Su saldo actual es de ${cuentas[numero_cuenta]["Saldo"]}"