class NodoArista:
    def __init__(self, destino, costo):
        self.destino = destino
        self.costo = costo
        self.sig = None


class NodoVertice:
    def __init__(self, distrito):
        self.distrito = distrito
        self.adyacentes = None
        self.sig = None


class Grafo:
    def __init__(self):
        self.inicio = None

    def _buscar_vertice(self, distrito):
        actual = self.inicio
        while actual is not None and actual.distrito != distrito:
            actual = actual.sig
        return actual

    def _obtener_vertice(self, distrito):
        vertice = self._buscar_vertice(distrito)
        if vertice is None:
            raise ValueError(f"El distrito {distrito} no está en la red")
        return vertice

    def _buscar_arista(self, vertice, destino):
        actual = vertice.adyacentes
        while actual is not None and actual.destino is not destino:
            actual = actual.sig
        return actual

    def _agregar_arista(self, origen, destino, costo):
        arista = NodoArista(destino, costo)
        if origen.adyacentes is None:
            origen.adyacentes = arista
            return
        actual = origen.adyacentes
        while actual.sig is not None:
            actual = actual.sig
        actual.sig = arista

    def agregar_distrito(self, distrito):
        if type(distrito) is not int or distrito < 1:
            raise ValueError("El distrito debe ser un entero mayor que cero")
        if self._buscar_vertice(distrito) is not None:
            raise ValueError(f"El distrito {distrito} ya está en la red")
        vertice = NodoVertice(distrito)
        if self.inicio is None:
            self.inicio = vertice
            return
        actual = self.inicio
        while actual.sig is not None:
            actual = actual.sig
        actual.sig = vertice

    def conectar(self, distrito_a, distrito_b, costo):
        vertice_a = self._obtener_vertice(distrito_a)
        vertice_b = self._obtener_vertice(distrito_b)
        if vertice_a is vertice_b:
            raise ValueError("Un distrito no puede conectarse consigo mismo")
        if type(costo) not in (int, float) or not costo > 0:
            raise ValueError("El costo debe ser un número mayor que cero")
        if self._buscar_arista(vertice_a, vertice_b) is not None:
            raise ValueError(f"Los distritos {distrito_a} y {distrito_b} ya están conectados")
        self._agregar_arista(vertice_a, vertice_b, costo)
        self._agregar_arista(vertice_b, vertice_a, costo)

    def mostrar_conexiones(self, distrito):
        arista = self._obtener_vertice(distrito).adyacentes
        if arista is None:
            print(f"El distrito {distrito} no tiene conexiones")
            return 
        while arista is not None:
            print(f"Distrito {distrito} - Distrito {arista.destino.distrito} | Costo: {arista.costo}")
            arista = arista.sig

    def hay_conexion(self, distrito_a, distrito_b):
        vertice_a = self._obtener_vertice(distrito_a)
        vertice_b = self._obtener_vertice(distrito_b)
        return self._buscar_arista(vertice_a, vertice_b) is not None

    def dfs(self, origen):
        """Devuelve los distritos alcanzados, en orden de visita y con el origen primero."""
        visitados = []
        self._dfs(self._obtener_vertice(origen), visitados)
        return visitados

    def _dfs(self, vertice, visitados):
        visitados.append(vertice.distrito)
        arista = vertice.adyacentes
        while arista is not None:
            if arista.destino.distrito not in visitados:
                self._dfs(arista.destino, visitados)
            arista = arista.sig

    def contar_alcanzables(self, origen):
        """No cuenta al distrito de origen."""
        return len(self.dfs(origen)) - 1


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    red = Grafo()
    assert debe_fallar(red.dfs, 1)
    red.agregar_distrito(1)
    assert red.dfs(1) == [1]
    assert red.contar_alcanzables(1) == 0

    for distrito in (2, 3, 4, 5, 6):
        red.agregar_distrito(distrito)
    red.conectar(1, 2, 4)
    red.conectar(1, 3, 2.5)
    red.conectar(2, 4, 1)
    red.conectar(3, 4, 7)
    red.conectar(5, 6, 3)

    assert red.hay_conexion(1, 2) and red.hay_conexion(2, 1)
    assert not red.hay_conexion(1, 4)
    assert red.dfs(1) == [1, 2, 4, 3]
    assert red.contar_alcanzables(1) == 3
    assert red.dfs(6) == [6, 5]

    assert debe_fallar(red.agregar_distrito, 1)
    assert debe_fallar(red.conectar, 1, 99, 1)
    assert debe_fallar(red.conectar, 1, 1, 1)
    assert debe_fallar(red.conectar, 2, 1, 1)
    assert debe_fallar(red.conectar, 1, 5, 0)
    assert debe_fallar(red.hay_conexion, 1, 99)


def demostrar():
    red = Grafo()
    for distrito in (4, 8, 11, 12, 13, 2):
        red.agregar_distrito(distrito)
    red.conectar(12, 13, 5)
    red.conectar(12, 11, 3)
    red.conectar(11, 8, 4)
    red.conectar(13, 8, 6)
    red.conectar(4, 11, 2)

    print("Conexiones del distrito 11:")
    red.mostrar_conexiones(11)
    print("\nConexiones del distrito 2:")
    red.mostrar_conexiones(2)
    print("\n¿12 y 13 están conectados?", "Sí" if red.hay_conexion(12, 13) else "No")
    print("¿12 y 4 están conectados?", "Sí" if red.hay_conexion(12, 4) else "No")
    print("DFS desde el 12:", red.dfs(12))
    print("Alcanzables desde el 12:", red.contar_alcanzables(12))
    print("Alcanzables desde el 2:", red.contar_alcanzables(2))


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()