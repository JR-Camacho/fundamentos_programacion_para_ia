# Definicion de clases con atributos y metodos
# Clase Persona 
class Persona:
    def __init__(self, nombre: str, edad: int, genero: str, peso: float, altura: float, color_ojos: str, color_cabello: str, nacionalidad: str = "República Dominicana"):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.peso = peso
        self.altura = altura
        self.color_ojos = color_ojos
        self.color_cabello = color_cabello
        self.nacionalidad = nacionalidad
        self.nivel = 1

    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")

    def cumplir_años(self):
        self.edad += 1
        print(f"Ahora tengo {self.edad} años.")

    def caminar(self):
        print(f"{self.nombre} está caminando.")

    def correr(self):
        print(f"{self.nombre} está corriendo.")

    def dormir(self):
        print(f"{self.nombre} está durmiendo.")

    def saltar(self):
        print(f"{self.nombre} está saltando.")


# Objetos
persona1 = Persona(nombre="Jose", edad=25, genero="Masculino", peso=60, altura=1.73, color_ojos="Marrón", color_cabello="Cataño oscuro")
persona2 = Persona(nombre="Ambra", edad=30, genero="Femenino", peso=57, altura=1.60, color_ojos="Negro", color_cabello="Negro")
persona3 = Persona(nombre="Dolly", edad=35, genero="Femenino", peso=55, altura=1.65, color_ojos="Azul", color_cabello="Marrón")


listado_personas = list([persona1, persona2, persona3])

print(persona1.caminar())

print(persona1.cumplir_años())

for persona in listado_personas:
    print(f"Nombre: {persona.nombre}, Edad: {persona.edad}")

    