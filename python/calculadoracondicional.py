print("============================")
print("        MI CALCULADORA      ")
print("============================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. divición")
    print("4. multiplicación")
    print("5. potencia")
    print("6. radicación")
    print("7. salir")
    print("----------------------------------")

    opcion = input("Elije una opció")

    if opcion == "1":
        num1 = input("Ingresa el pimer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la suma es:" ,num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la resta es:" ,num1 - num2)

    elif opcion == "3":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la divición es:" , num1 / num2)

    elif opcion == "4":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la multiplicación es:" , num1 * num2)

    elif opcion == "5":
        num1 = input("Ingresa el primer número:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la potencia ea:" , num1 ** num2)

    elif opcion == "6":
        num1 = input("Ingresa el primer número:")  
        num1 = int(num1) 
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("El resultado de la radicación es:" , num1 **(1/ num2) )

    elif opcion == "7":
        print("!GRACIAS POR USAR LA CALCULADORA!")
        break

    else:
        print("Opción incorrecta. Intente nuevamente.")


print("============================")
print("       HASTA PRONTO         ")
print("============================")





