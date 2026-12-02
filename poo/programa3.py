
class Carrito:
    def __init__(self, usuario, productos):
        self.usuario = usuario
        self.productos = productos
    # 1. Representación legible e informal
    def __str__(self):
        return f"Carrito de {self.usuario} ({len(self.productos)} productos)"
    # 2. Dimensión y colección nativa len()
    def __len__(self):
        return len(self.productos)
    # 3. Comparación para ordenamiento (<)
    def __lt__(self, otro):
        return len(self) < len(otro)

c1 = Carrito("Ana", ["Pan", "Leche"])
print(c1) # Salida: Carrito de Ana (2 productos)
print(len(c1)) # Salida: 2
