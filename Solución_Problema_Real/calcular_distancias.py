# Distancias simuladas usando números aleatorios
import random

# Generar distancias entre todos los puntos
def calcular_distancias(lista_nombres):
    dist = {}
    for o in lista_nombres:
        dist[o] = {}
        for d in lista_nombres:
            if o == d:
                dist[o][d] = 0
            else:
                dist[o][d] = random.randint(5, 60)
    return dist 