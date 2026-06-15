class Producto:
    # Constructor: define los atributos
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Método especial para mostrar la información
    def __str__(self):
        return f"🍽️ {self.nombre} | Precio: ${self.precio:.2f} | Categoría: {self.categoria}"