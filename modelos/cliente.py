class Cliente:
    def __init__(self, nombre, telefono, correo=""):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.pedidos = []

    # Agregar un pedido
    def agregar_pedido(self, producto):
        self.pedidos.append(producto)

    # Mostrar datos del cliente
    def __str__(self):
        return f"👤 Cliente: {self.nombre} | Teléfono: {self.telefono} | Pedidos: {len(self.pedidos)}"