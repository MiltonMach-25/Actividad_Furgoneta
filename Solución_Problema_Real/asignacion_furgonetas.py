# Búsqueda binaria normal
def busqueda_binaria(lista, objetivo, inicio=0, fin=None):
    if fin is None:
        fin = len(lista) - 1
    if inicio > fin:
        return False
    medio = (inicio + fin) // 2
    if lista[medio] == objetivo:
        return True
    if lista[medio] < objetivo:
        return busqueda_binaria(lista, objetivo, medio+1, fin)
    return busqueda_binaria(lista, objetivo, inicio, medio-1)

# Asignar clientes a furgonetas según capacidad
def asignar_furgonetas(grafo, capacidad):
    clientes = [c for c in grafo.nodos.values() if c.nombre != "Almacen"]
    clientes.sort(key=lambda x: x.demanda)

    rutas = []
    temp = []
    cargado = 0

    for c in clientes:
        if cargado + c.demanda <= capacidad:
            temp.append(c.nombre)
            cargado += c.demanda
        else:
            rutas.append(temp)
            temp = [c.nombre]
            cargado = c.demanda

    if temp:
        rutas.append(temp)

    return rutas
