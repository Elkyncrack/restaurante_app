# Modelo Producto: representa un plato, bebida o producto del restaurante

class Producto:
    def __init__(self, codigo, nombre, precio, categoria):
        """Inicializa los atributos básicos de un producto."""
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def actualizar_precio(self, nuevo_precio):
        """Actualiza el precio del producto si el valor es válido."""
        if nuevo_precio > 0:
            self.precio = nuevo_precio

    def __str__(self):
        """Devuelve una representación legible en texto del producto."""
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"
