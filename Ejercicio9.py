# Ejercicio 9 -- La red de comunicación de los rebeldes **Estructura: Grafo**


class Arista:
    """Nodo de la lista de adyacencia de un distrito."""

    def __init__(self, destino, costo):
        self.destino = destino        # referencia al Vertice vecino
        self.costo = costo
        self.siguiente = None


class Vertice:
    """Nodo de la lista de distritos."""

    def __init__(self, distrito):
        self.distrito = distrito
        self.adyacentes = None        # primera Arista
        self.visitado = False
        self.siguiente = None


class Grafo:
    def __init__(self):
        self.primero = None

    def _buscar_vertice(self, distrito):
        actual = self.primero
        while actual is not None and actual.distrito != distrito:
            actual = actual.siguiente
        return actual

    def _buscar_arista(self, vertice, destino):
        actual = vertice.adyacentes
        while actual is not None and actual.destino is not destino:
            actual = actual.siguiente
        return actual
    
    def agregar_distrito(self, distrito):
        if self._buscar_vertice(distrito):
            return False
        nuevo = Vertice(distrito)
        if self.primero is None:
            self.primero = nuevo
        else:
            actual = self.primero
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        return True
    
    def conectar(self, origen, destino, costo):
        """Crea la conexión en ambos sentidos. Si ya existe, actualiza el costo."""
        v1 = self._buscar_vertice(origen)
        v2 = self._buscar_vertice(destino)
        if v1 is None or v2 is None or v1 is v2 or costo < 0:
            return False
        self._agregar_arista(v1, v2, costo)
        self._agregar_arista(v2, v1, costo)
        return True

    def _agregar_arista(self, vertice, destino, costo):
        existente = self._buscar_arista(vertice, destino)
        if existente:
            existente.costo = costo
            return
        nueva = Arista(destino, costo)
        if vertice.adyacentes is None:
            vertice.adyacentes = nueva
            return
        actual = vertice.adyacentes
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nueva
    
    def mostrar_vecinos(self, distrito):
        vertice = self._buscar_vertice(distrito)
        if vertice is None:
            print(f"El distrito {distrito} no existe.")
            return
        if vertice.adyacentes is None:
            print(f"El distrito {distrito} no tiene conexiones.")
        actual = vertice.adyacentes
        while actual is not None:
            print(f"Distrito {actual.destino.distrito} (costo {actual.costo})")
            actual = actual.siguiente
    
    def hay_conexion(self, origen, destino):
        v1 = self._buscar_vertice(origen)
        v2 = self._buscar_vertice(destino)
        if v1 is None or v2 is None:
            return False
        return self._buscar_arista(v1, v2) is not None
    
    def _reiniciar_visitados(self):
        actual = self.primero
        while actual is not None:
            actual.visitado = False
            actual = actual.siguiente

    def _dfs(self, vertice, mostrar):
        """Visita desde el vértice y devuelve cuántos vértices visitó."""
        vertice.visitado = True
        if mostrar:
            print(vertice.distrito, end=" ")
        cantidad = 1
        arista = vertice.adyacentes
        while arista is not None:
            if not arista.destino.visitado:
                cantidad += self._dfs(arista.destino, mostrar)
            arista = arista.siguiente
        return cantidad

    def dfs(self, origen):
        vertice = self._buscar_vertice(origen)
        if vertice is None:
            print(f"El distrito {origen} no existe.")
            return
        self._reiniciar_visitados()
        self._dfs(vertice, mostrar=True)
        print()

    def recorrido_completo(self):
        """Recorre todo el grafo, una línea por cada grupo aislado."""
        self._reiniciar_visitados()
        actual = self.primero
        while actual is not None:
            if not actual.visitado:
                self._dfs(actual, mostrar=True)
                print()
            actual = actual.siguiente

    
    def contar_alcanzables(self, origen):
        vertice = self._buscar_vertice(origen)
        if vertice is None:
            return None
        self._reiniciar_visitados()
        return self._dfs(vertice, mostrar=False) - 1


if __name__ == "__main__":
    red = Grafo()
    for distrito in (13, 12, 11, 8, 4, 2):
        red.agregar_distrito(distrito)

    red.conectar(13, 12, 5)
    red.conectar(13, 8, 7)
    red.conectar(12, 11, 3)
    red.conectar(11, 8, 4)
    red.conectar(4, 2, 6)       # grupo separado del resto

    print("Conexiones del distrito 13:")
    red.mostrar_vecinos(13)

    print("\n¿13 conectado con 12?", red.hay_conexion(13, 12))
    print("¿13 conectado con 11?", red.hay_conexion(13, 11))

    print("\nDFS desde el 13:")
    red.dfs(13)

    print("\nAlcanzables desde el 13:", red.contar_alcanzables(13))
    print("Alcanzables desde el 4:", red.contar_alcanzables(4))

    print("\nRecorrido completo:")
    red.recorrido_completo()