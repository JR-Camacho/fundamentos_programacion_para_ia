class Perro:
    tipo_animal = "Perro"
    def hacer_sonido(self):
        return "¡Guau, guau!"
    
class Gato:
    tipo_animal = "Gato"
    def hacer_sonido(self):
        return "¡Miau, miau!"

class Gallo:
    tipo_animal = "Gallo"
    def hacer_sonido(self):
        return "¡Kikirikí!"

def emitir_sonidos(animales):
    for a in animales:
        print("El ", a.tipo_animal, " dice: ", a.hacer_sonido()) # Polimorfismo
# 3. Ejecución polimórfica sin condicionales
lista_animales = [Perro(), Gato(), Gallo()]
emitir_sonidos(lista_animales)


class Animal:
    def __init__(self, tipo, sonido):
        self.tipo = tipo
        self.sonido = sonido

    def hacer_sonido(self):
        return f"El {self.tipo} dice: {self.sonido}"

lista_animales = [
    {
        "tipo": "Perro",
        "sonido": "¡Guau, guau!"
    },
    {
        "tipo": "Gato",
        "sonido": "¡Miau, miau!"
    },
    {
        "tipo": "Gallo",
        "sonido": "¡Kikirikí!"
    }
]

# gato = Animal("Gato", "¡Miau, miau!")
# perro = Animal("Perro", "¡Guau, guau!")
# gallo = Animal("Gallo", "¡Kikirikí!")

# print(gato.hacer_sonido())
# print(perro.hacer_sonido())
# print(gallo.hacer_sonido())

for animal in lista_animales:
    a = Animal(animal.get("tipo"), animal.get("sonido"))
    print(a.hacer_sonido())