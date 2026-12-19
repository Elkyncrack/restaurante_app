# Punto de arranque del sistema de gestión de restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    # 1. Crear la instancia principal del servicio Restaurante
    mi_restaurante = Restaurante("Sabores del Pacífico")

    # 2. Crear objetos Producto (platos y bebidas)
    plato_1 = Producto("P01", "Encebollado Mixto", 4.50, "Plato Fuerte")
    plato_2 = Producto("P02", "Ceviche de Camarón", 7.00, "Plato Fuerte")
    bebida_1 = Producto("B01", "Jugo de Naranja Natural", 1.75, "Bebida")

    # Agregar productos al menú del restaurante
    mi_restaurante.agregar_producto(plato_1)
    mi_restaurante.agregar_producto(plato_2)
    mi_restaurante.agregar_producto(bebida_1)

    # 3. Crear objetos Cliente
    cliente_1 = Cliente("0912345678", "Elkyn indio", "0991112233")
    cliente_2 = Cliente("0987654321", "mafer indio", "0984445566")

    # Registrar clientes en el sistema
    mi_restaurante.registrar_cliente(cliente_1)
    mi_restaurante.registrar_cliente(cliente_2)

    # 4. Mostrar información registrada en consola
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

    # 5. Simular la toma de pedidos
    mi_restaurante.registrar_pedido(cliente_1, [plato_1, bebida_1])
    mi_restaurante.registrar_pedido(cliente_2, [plato_2, bebida_1])

    # Mostrar resumen final de pedidos
    mi_restaurante.mostrar_pedidos()

if __name__ == "__main__":
    main()
