# Proyecto: Optimización de Rutas para Furgonetas

Este trabajo es una simulación donde se organiza la entrega de paquetes desde un almacén hacia varios clientes.  
La idea es repartir las entregas entre varias furgonetas y mostrar una ruta posible para cada una, usando conceptos que hemos visto en clase como:

- Clases constructoras  
- Grafos  
- Listas ordenadas  
- Búsqueda binaria  
- Asignación de rutas  
- Cálculo básico de distancias  
- Estructuras simples para organizar datos  

El programa no usa APIs externas porque el ejercicio consiste en simular el problema dentro del código.


---

## ¿Qué hace el programa?

1. Crea un **almacén** y varios **clientes** con:
   - Nombre  
   - Ubicación simulada  
   - Demanda (cuántos paquetes necesita)

2. Genera una tabla de distancias entre todos los clientes y el almacén.

3. Asigna los clientes a las furgonetas según:
   - Capacidad máxima
   - Demanda total acumulada

4. Ordena los nombres de los clientes y permite:
   - Ver si un cliente existe con **búsqueda binaria**
   - Imprimir las rutas asignadas

5. Muestra:
   - Datos del grafo  
   - Distancias  
   - Rutas finales  
   - Cada vehículo con su secuencia de entregas  

---

## ¿Cómo se usa?

Cuando ejecutes el archivo principal `main.py`, aparece algo parecido a esto:


Bienvenido al organizador de rutas

    - Mostrar clientes

    - Mostrar distancias

    - Buscar cliente

    - Ver rutas de furgonetas

    - Salir


### Ejemplo de ejecución de la opción 3 (buscar cliente)

Ingrese el nombre del cliente a buscar: Cliente_7

Resultado: El cliente sí está registrado.


### Ejemplo de ejecución de la opción 4 (ver rutas)

Vehículo 1: Almacén → Cliente_1 → Cliente_4 → Cliente_7 → Almacén
Vehículo 2: Almacén → Cliente_2 → Cliente_5 → Cliente_6 → Almacén
Vehículo 3: Almacén → Cliente_3 → Cliente_8 → Cliente_9 → Almacén


---

## ¿Qué archivos contiene el proyecto?

- **main.py**  
  Ejecuta el programa y muestra el menú.

- **nodo.py**  
  Contiene la clase del punto con sus datos.

- **grafo.py**  
  Administra todos los clientes, distancias y rutas.

- **rutas.py**  
  Genera clientes falsos, calcula distancias y datos base.

Cada archivo está separado para que sea más fácil de leer y mantener.

---

## ¿Cómo ejecutar?

1. Asegúrate de tener Python 3.
2. Coloca todos los archivos en la misma carpeta.
3. Ejecuta:

python main.py


---

## Notas

- El proyecto usa números y ubicaciones simuladas.
- Todo está hecho con estructuras simples para entender mejor el funcionamiento.
- El trabajo sirve como base para estudiar grafos, recursividad y manejo de datos.
