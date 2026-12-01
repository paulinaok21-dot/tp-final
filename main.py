from concesionaria import Auto, Concesionaria, Venta

concesionaria = Concesionaria("Autos del Futuro")

opcion = 1

while opcion != 0:

    print("\n===== CONCESIONARIA =====")
    print("1. Ingresar un auto")
    print("2. Mostrar autos disponibles")
    print("3. Vender un auto")
    print("4. Financiar un auto")
    print("5. Solicitar test drive")
    print("6. Mostrar autos vendidos")
    print("0. Salir")

    opcion = int(input("Ingrese una opcion: "))

    if opcion == 1:
        codigo = int(input("Codigo del auto: "))
        marca = input("Marca: ")
        modelo = input("Modelo: ")
        año = int(input("Año: "))
        precio = float(input("Precio: "))

        auto = Auto(codigo, marca, modelo, año, precio)
        concesionaria.ingresar_auto(auto)

    elif opcion == 2:
        concesionaria.mostrar_autos()

    elif opcion == 3:
        codigo = int(input("Ingrese el codigo del auto: "))
        concesionaria.vender_auto(codigo)

    elif opcion == 4:
        codigo = int(input("Ingrese el codigo del auto: "))
        cuotas = int(input("Ingrese la cantidad de cuotas: "))
        concesionaria.financiar(codigo, cuotas)

    elif opcion == 5:
        codigo = int(input("Ingrese el codigo del auto: "))
        concesionaria.test_drive(codigo)

    elif opcion == 6:
        concesionaria.mostrar_ventas()

    elif opcion == 0:
        print("Gracias por utilizar el programa.")

    else:
        print("Opcion incorrecta.")