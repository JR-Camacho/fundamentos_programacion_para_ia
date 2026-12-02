class Vehiculo:
    def __init__(self, marca, modelo, cantidad_pasajeros = None):
        self.marca = marca
        self.modelo = modelo
        self.cantidad_pasajeros = cantidad_pasajeros

    def describir(self):
        return f"{self.marca} {self.modelo}"
    # 2. Subclase (Clase Hija) usando super()
    
class Auto(Vehiculo): # Automoviles
    def __init__(self, marca, modelo, puertas):
    # Llama al constructor de Vehiculo
        super().__init__(marca, modelo)
        self.puertas = puertas # Atributo nuevo
    
    def describir(self):
    # Extiende la funcionalidad base
        return f"{super().describir()} ({self.puertas} puertas)"

class Avion(Vehiculo):
    def __init__(self, marca, modelo, cantidad_pasajeros, cantidad_turbinas, aerolinea):
        super().__init__(marca, modelo, cantidad_pasajeros)
        self.cantidad_turbinas = cantidad_turbinas
        self.aerolinea = aerolinea 

    def describir(self):
        return f"{super().describir()} con {self.cantidad_turbinas} turbinas y con un soporte para {self.cantidad_pasajeros} pasajeros, listo para usarse a traves de {self.aerolinea}"

carro = Auto("Toyota", "Corolla", 4)
print(carro.describir()) # Toyota Corolla (4 puertas)

avion = Avion("Boeing", "737", 8, 200, "JetBlue")
print(avion.describir())


# vehiculo = Vehiculo("Toyota", 'Corolla')
# print(vehiculo.cantidad_pasajeros) 