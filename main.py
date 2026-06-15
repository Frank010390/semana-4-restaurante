from servicios.restaurante import RestauranteServicio
from modelos.producto import Producto
from modelos.cliente import Cliente

# Ejecución del programa
if __name__ == "__main__":
    # Creamos el restaurante
    mi_restaurante = RestauranteServicio("El Buen Sabor")

    # Agregamos productos
    p1 = Producto("Hamburguesa Completa", 4.50, "Comida Rápida")
    p2 = Producto("Ensalada Fresca", 3.25, "Saludable")
    p3 = Producto("Jugo de Naranja", 1.60, "Bebidas")

    mi_restaurante.agregar_producto(p1)
    mi_restaurante.agregar_producto(p2)
    mi_restaurante.agregar_producto(p3)

    # Agregamos clientes
    c1 = Cliente("María López", "0987456123", "maria@correo.com")
    c2 = Cliente("Carlos Ruiz", "0991237890")

    c1.agregar_pedido(p1)
    c1.agregar_pedido(p3)

    mi_restaurante.agregar_cliente(c1)
    mi_restaurante.agregar_cliente(c2)

    # Mostramos la información
    print("=" * 60)
    mi_restaurante.mostrar_menu()
    print("=" * 60)
    mi_restaurante.mostrar_clientes()
    print("=" * 60)