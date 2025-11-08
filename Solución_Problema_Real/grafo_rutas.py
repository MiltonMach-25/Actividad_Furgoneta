from punto_entrega import Punto

# Clase para manejar el grafo
class Grafo:
    def __init__(self):
        self.nodos = {}
        self.distancias = {}

    # Agregar punto del mapa
    def agregar_punto(self, nombre, demanda=0, ventana=(0,24)):
        if nombre not in self.nodos:
            self.nodos[nombre] = Punto(nombre, demanda, ventana)

    # Conectar dos puntos con distancia
    def conectar(self, origen, destino, distancia):
        if origen not in self.distancias:
            self.distancias[origen] = {}
        self.distancias[origen][destino] = distancia
        self.nodos[origen].vecinos.append(destino)

    # Mostrar puntos registrados
    def mostrar_puntos(self):
        print("\nPuntos registrados:")
        for nombre, p in self.nodos.items():
            print(f"{nombre}  demanda:{p.demanda}  ventana:{p.ventana}")
