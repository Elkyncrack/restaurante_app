# Servicio Restaurante: administra productos, clientes y pedidos del sistema

class Restaurante:
    def __init__(self, nombre_restaurante):
        """Inicializa el restaurante con listas vacías para productos, clientes y pedidos."""
        self.nombre_restaurante = nombre_restaurante
        self.menu = []
        self.clientes = []
        self.pedidos = []

    def agregar_producto(self, producto):
        """Registra un objeto Producto en el menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema."""
        self.clientes.append(cliente)

    def registrar_pedido(self, cliente, lista_productos):
        """Crea un pedido asociado a un cliente y calcula el total a pagar."""
        total = sum(prod.precio for prod in lista_productos)
        pedido = {
            "cliente": cliente,
            "productos": lista_productos,
            "total": total
        }
        self.pedidos.append(pedido)
        print(f"\nPedido registrado con éxito para {cliente.nombre}. Total: ${total:.2f}")

    def mostrar_menu(self):
        """Muestra de forma organizada todos los productos disponibles."""
        print(f"\n=== MENÚ DE {self.nombre_restaurante.upper()} ===")
        for producto in self.menu:
            print(f"  - {producto}")

    def mostrar_clientes(self):
        """Muestra la lista de clientes registrados."""
        print("\n=== CLIENTES REGISTRADOS ===")
        for cliente in self.clientes:
            print(f"  - {cliente}")

    def mostrar_pedidos(self):
        """Muestra el resumen de todos los pedidos realizados."""
        print("\n=== RESUMEN DE PEDIDOS ===")
        for i, pedido in enumerate(self.pedidos, start=1):
            print(f"\nPedido #{i} - {pedido['cliente'].nombre}")
            for prod in pedido["productos"]:
                print(f"   * {prod.nombre}: ${prod.precio:.2f}")
            print(f"   TOTAL A PAGAR: ${pedido['total']:.2f}")
