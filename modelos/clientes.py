# Modelo Cliente: representa a una persona que realiza pedidos en el restaurante

class Cliente:
    def __init__(self, cedula, nombre, telefono):
        """Inicializa los datos de identificación y contacto del cliente."""
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        """Devuelve una representación legible en texto del cliente."""
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Tel: {self.telefono}"
