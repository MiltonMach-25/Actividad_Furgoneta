# Programa principal del sistema de furgonetas

from grafo_rutas import Grafo
from calcular_distancias import calcular_distancias
from asignacion_furgonetas import asignar_furgonetas, busqueda_binaria

# Crear grafo general

grafo = Grafo()

# Agregar almacén

grafo.agregar_punto("Almacen", demanda=0)


# Crear clientes simulados

import random 
for i in range(1, 21):
    nombre = f"Cliente_{i}"
    demanda = random.randint(1, 5)
    ventana = (8, 18)
    grafo.agregar_punto(nombre, demanda, ventana)

# Crear distancias simuladas

nombres = list(grafo.nodos.keys())
distancias = calcular_distancias(nombres)

for o in distancias:
    for d in distancias[o]:
        grafo.conectar(o, d, distancias[o][d])

# Menú principal
def menu():
    while True:
        print("\n--- SISTEMA DE ENTREGA CON FURGONETAS ---")
        print("1. Ver puntos registrados")
        print("2. Asignar rutas a furgonetas")
        print("3. Buscar cliente en lista ordenada")
        print("4. Salir")

        op = input("\nSeleccione una opción: ")

        if op == "1":
            grafo.mostrar_puntos()

        elif op == "2":
            rutas = asignar_furgonetas(grafo, capacidad=20)
            print("\nRutas asignadas:")
            for i, r in enumerate(rutas):
                print(f"Furgoneta {i+1}: Almacen -> {' -> '.join(r)} -> Almacen")

        elif op == "3":
            lista_ordenada = sorted(nombres)
            print("\nLista ordenada de puntos:")
            print(lista_ordenada)
            nombre = input("Cliente a buscar: ")
            resultado = busqueda_binaria(lista_ordenada, nombre)
            print("Encontrado" if resultado else "No encontrado")

        elif op == "4":
            print("Saliendo del sistema.")
            break

        else:
            print("Opción inválida.")

menu()
