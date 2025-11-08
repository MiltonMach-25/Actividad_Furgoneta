# Sistema de Rutas con Furgonetas

Este proyecto simula la asignación de rutas para una empresa de entregas.  
Las distancias y los clientes se generan dentro del programa.  
No usa APIs porque el problema real no lo requiere.

---

## Archivos del proyecto

```
punto_entrega.py       → clase para cada punto
grafo_rutas.py         → manejo de nodos y conexiones
calcular_distancias.py → distancias simuladas
asignacion_furgonetas.py → reparto de clientes + búsqueda binaria
programa_principal.py  → archivo que se ejecuta
```

---

## Cómo se ejecuta

```
python programa_principal.py
```

---

## Menú del programa

```
1. Ver puntos registrados
2. Asignar rutas a furgonetas
3. Buscar cliente en lista ordenada
4. Salir
```

---

## Explicación del menú

### 1. Ver puntos  
Muestra todos los clientes creados, con su demanda y su ventana de tiempo.

### 2. Asignar rutas  
Las furgonetas tienen capacidad limitada.  
Los clientes se organizan según su demanda.

Ejemplo real generado por el programa:

```
Furgoneta 1: Almacen -> Cliente_2 -> Cliente_5 -> Cliente_7 -> Almacen
```

### 3. Búsqueda binaria  
Permite buscar un cliente en una lista ordenada.

---

## Conceptos aplicados

- Grafos  
- Constructores  
- Recursividad (búsqueda binaria)  
- Listas ordenadas  
- Bucles  
- Gestión básica de rutas  
- Capacidad de vehículos  

Todo escrito en un estilo sencillo y universitario.

