class Auto:
    def __init__(self, codigo, marca, modelo, año, precio):
        self.codigo = codigo
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.precio = precio


class Concesionaria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.autos = []
        self.ventas = []

    def ingresar_auto(self, auto):
        self.autos.append(auto)
        print("Auto ingresado correctamente.")

    def mostrar_autos(self):
        print("\n--- AUTOS DISPONIBLES ---")

        if len(self.autos) == 0:
            print("No hay autos disponibles.")
        else:
            for auto in self.autos:
                print("----------------------")
                print("Codigo:", auto.codigo)
                print("Marca:", auto.marca)
                print("Modelo:", auto.modelo)
                print("Año:", auto.año)
                print("Precio: $", auto.precio)

    def buscar_auto(self, codigo):
        for auto in self.autos:
            if auto.codigo == codigo:
                return auto
        return None

    def vender_auto(self, codigo):
        auto = self.buscar_auto(codigo)

        if auto != None:
            self.autos.remove(auto)
            self.ventas.append(auto)
            print("Auto vendido correctamente.")
        else:
            print("El auto no esta disponible.")

    def mostrar_ventas(self):
        print("\n--- AUTOS VENDIDOS ---")

        if len(self.ventas) == 0:
            print("Todavia no hay ventas.")
        else:
            for auto in self.ventas:
                print(auto.marca, auto.modelo,
                      "- Precio: $", auto.precio)

    def financiar(self, codigo, cuotas):
        auto = self.buscar_auto(codigo)

        if auto != None:
            if cuotas > 0:
                valor = auto.precio / cuotas
                print("Valor de cada cuota: $", valor)
            else:
                print("Cantidad de cuotas incorrecta.")
        else:
            print("El auto no esta disponible.")

    def test_drive(self, codigo):
        auto = self.buscar_auto(codigo)

        if auto != None:
            print("Test drive solicitado para:",
                  auto.marca, auto.modelo)
        else:
            print("El auto no esta disponible.")