def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class NodoArista:
    def __init__(self, destino_id, costo):
        self.destino_id = destino_id
        self.costo = costo
        self.siguiente = None


class NodoVertice:
    def __init__(self, id_distrito, nombre):
        self.id_distrito = id_distrito
        self.nombre = nombre
        self.adyacentes = None  # Cabeza de la lista de aristas
        self.siguiente = None


class NodoVisitado:
    def __init__(self, id_distrito):
        self.id_distrito = id_distrito
        self.siguiente = None


class ListaVisitados:
    def __init__(self):
        self.cabeza = None
        self.tamanio = 0

    def contiene(self, id_distrito):
        actual = self.cabeza
        while actual is not None:
            if actual.id_distrito == id_distrito:
                return True
            actual = actual.siguiente
        return False

    def agregar(self, id_distrito):
        if not self.contiene(id_distrito):
            nuevo = NodoVisitado(id_distrito)
            nuevo.siguiente = self.cabeza
            self.cabeza = nuevo
            self.tamanio += 1


class GrafoRebelde:
    def __init__(self):
        self.vertices = None
        self.cantidad_vertices = 0

    def esta_vacio(self):
        return self.vertices is None

    def _buscar_vertice(self, id_distrito):
        actual = self.vertices
        while actual is not None:
            if actual.id_distrito == id_distrito:
                return actual
            actual = actual.siguiente
        return None

    def agregar_distrito(self, id_distrito, nombre):
        id_val = _entero_valido(id_distrito, "id_distrito", minimo=1)
        nombre_val = _texto_valido(nombre, "nombre")

        if self._buscar_vertice(id_val) is not None:
            print(f"Error: el Distrito #{id_val} ya existe en la red.")
            return False

        nuevo = NodoVertice(id_val, nombre_val)
        nuevo.siguiente = self.vertices
        self.vertices = nuevo
        self.cantidad_vertices += 1
        return True

    def _agregar_arista_dirigida(self, origen, destino_id, costo):
        actual = origen.adyacentes
        while actual is not None:
            if actual.destino_id == destino_id:
                return False
            actual = actual.siguiente

        nueva = NodoArista(destino_id, costo)
        nueva.siguiente = origen.adyacentes
        origen.adyacentes = nueva
        return True

    def conectar_distritos(self, id_origen, id_destino, costo):
        costo_val = _entero_valido(costo, "costo", minimo=1)

        if id_origen == id_destino:
            print(f"Error: no se puede conectar el Distrito #{id_origen} consigo mismo.")
            return False

        origen = self._buscar_vertice(id_origen)
        destino = self._buscar_vertice(id_destino)

        if origen is None or destino is None:
            print(f"Error: ambos distritos ({id_origen} y {id_destino}) deben existir en la red.")
            return False

        agregada_ida = self._agregar_arista_dirigida(origen, id_destino, costo_val)
        self._agregar_arista_dirigida(destino, id_origen, costo_val)

        if not agregada_ida:
            print(f"Aviso: ya existe una conexión directa entre Distrito #{id_origen} y #{id_destino}.")
            return False

        return True

    def mostrar_conexiones_directas(self, id_distrito):
        vertice = self._buscar_vertice(id_distrito)
        if vertice is None:
            print(f"El Distrito #{id_distrito} no existe en la red.")
            return

        if vertice.adyacentes is None:
            print(f"{vertice.nombre} (ID #{id_distrito}) no tiene conexiones directas.")
            return

        print(f"Conexiones directas de {vertice.nombre} (ID #{id_distrito}):")
        arista = vertice.adyacentes
        while arista is not None:
            destino = self._buscar_vertice(arista.destino_id)
            nombre_dest = destino.nombre if destino is not None else f"Distrito {arista.destino_id}"
            print(f"  -> {nombre_dest} (ID #{arista.destino_id}) | Tiempo de transmisión: {arista.costo} min")
            arista = arista.siguiente

    def existe_conexion_directa(self, id_origen, id_destino):
        origen = self._buscar_vertice(id_origen)
        destino = self._buscar_vertice(id_destino)

        if origen is None or destino is None:
            print(f"Error: uno o ambos distritos ({id_origen}, {id_destino}) no existen en la red.")
            return False

        arista = origen.adyacentes
        while arista is not None:
            if arista.destino_id == id_destino:
                print(
                    f"Sí existe conexión directa entre Distrito #{id_origen} y #{id_destino} "
                    f"(costo: {arista.costo} min)."
                )
                return True
            arista = arista.siguiente

        print(f"No existe conexión directa entre Distrito #{id_origen} y #{id_destino}.")
        return False

    def recorrido_dfs(self, id_origen, mostrar=True):
        origen = self._buscar_vertice(id_origen)
        if origen is None:
            if mostrar:
                print(f"Error: el Distrito #{id_origen} no existe en la red.")
            return None

        visitados = ListaVisitados()
        if mostrar:
            print(f"Recorrido DFS desde {origen.nombre} (ID #{id_origen}):")

        self._dfs_rec(origen, visitados, mostrar)
        return visitados

    def _dfs_rec(self, vertice, visitados, mostrar):
        visitados.agregar(vertice.id_distrito)
        if mostrar:
            print(f"  - Visitado: {vertice.nombre} (ID #{vertice.id_distrito})")

        arista = vertice.adyacentes
        while arista is not None:
            if not visitados.contiene(arista.destino_id):
                vecino = self._buscar_vertice(arista.destino_id)
                if vecino is not None:
                    self._dfs_rec(vecino, visitados, mostrar)
            arista = arista.siguiente

    def contar_alcanzables(self, id_origen):
        visitados = self.recorrido_dfs(id_origen, mostrar=False)
        if visitados is None:
            print(f"Error: el Distrito #{id_origen} no existe en la red.")
            return 0

        # Se resta 1 para no contar el propio distrito de origen
        alcanzables = visitados.tamanio - 1
        print(f"Distritos alcanzables desde el Distrito #{id_origen}: {alcanzables}")
        return alcanzables


if __name__ == "__main__":
    red = GrafoRebelde()

    print("--- Pruebas con grafo vacío ---")
    red.mostrar_conexiones_directas(12)
    red.existe_conexion_directa(12, 13)
    red.recorrido_dfs(12)
    red.contar_alcanzables(12)

    print("\n--- Carga de distritos y validaciones ---")
    for id_d, nombre in [
        (13, "Distrito 13"),
        (12, "Distrito 12"),
        (11, "Distrito 11"),
        (8, "Distrito 8"),
        (4, "Distrito 4"),
        (2, "Distrito 2"),  # quedará desconectado para probar grafos disconexos
    ]:
        red.agregar_distrito(id_d, nombre)

    red.agregar_distrito(12, "Distrito Duplicado")

    print("\n--- Conexiones (canales bidireccionales con costo) ---")
    red.conectar_distritos(13, 12, 15)
    red.conectar_distritos(12, 11, 20)
    red.conectar_distritos(11, 8, 12)
    red.conectar_distritos(8, 13, 25)  # forma un ciclo para probar control de visitados
    red.conectar_distritos(8, 4, 30)

    # Validaciones de error
    red.conectar_distritos(12, 12, 5)
    red.conectar_distritos(13, 12, 15)
    red.conectar_distritos(12, 99, 10)

    print("\n--- Conexiones directas ---")
    red.mostrar_conexiones_directas(13)
    red.mostrar_conexiones_directas(2)

    print("\n--- Verificación de conexión directa ---")
    red.existe_conexion_directa(13, 12)
    red.existe_conexion_directa(12, 4)

    print("\n--- Recorrido DFS y distritos alcanzables ---")
    red.recorrido_dfs(13)
    red.contar_alcanzables(13)

    print("\n--- Prueba en vértice desconectado (Distrito 2) ---")
    red.recorrido_dfs(2)
    red.contar_alcanzables(2)