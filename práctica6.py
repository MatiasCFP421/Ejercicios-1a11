pin_correcto = 4321
saldo = 50000
intentos = 0
intentos_max = 3

while intentos < intentos_max:
    pin = int(input("Ingrese el PIN: "))

    if pin == pin_correcto:
        opcion = "0"
        while opcion != "3":
            print("\n---CAJERO AUTOMÁTICO---")
            print("1. Consultar saldo")
            print("2. Depositar dinero")
            print("3. Salir")

            opcion = input("Elige una opción (1/2/3): ")

            if opcion == "1":
                print("Saldo disponible: $", saldo)
            elif opcion == "2":
                print("Operación realizada correctamente")
            elif opcion == "3":
                print("Gracias por utilizar el cajero")
            else:
                print("Operación inválida. Ingrese 1,2 o 3")
        break
    else:
        print("PIN incorrecto")
        intentos += 1
if intentos == intentos_max:
    print ("Tarjeta bloqueda")



            

        