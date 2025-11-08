# Clase para guardar cada punto de entrega
class Punto:
    def __init__(self, nombre, demanda, ventana):
        self.nombre = nombre
        self.demanda = demanda
        self.ventana = ventana
        self.vecinos = []

    def __repr__(self):
        return f"Punto({self.nombre}, demanda={self.demanda})"
