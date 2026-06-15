from modelos.producto import Producto
from modelos.cliente import Cliente

# Clase principal que gestiona el sistema
class RestauranteServicio:
    def __init__(self, nombre_restaurante):
        self.nombre = nombre_restaurante
        self.lista_productos = []
        self.lista_clientes = []

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.lista_productos.append(producto)

    def agregar_cliente(self, cliente):
        if isinstance(cliente, Cliente):
            self.lista_clientes.append(cliente)

    def mostrar_menu(self):
        print(f"\n📋 MENÚ: {self.nombre}")
        if not self.lista_productos:
            print("Sin productos registrados.")
        for item in self.lista_productos:
            print(item)

    def mostrar_clientes(self):
        print(f"\n👥 CLIENTES REGISTRADOS")
        if not self.lista_clientes:
            print("Sin clientes registrados.")
        for persona in self.lista_clientes:
            print(persona)