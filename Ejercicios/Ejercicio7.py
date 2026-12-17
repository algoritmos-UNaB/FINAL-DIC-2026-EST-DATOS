def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1, maximo=None):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"El campo '{campo}' debe ser un entero <= {maximo}.")
    return valor


class SectorArena:
    def __init__(self, codigo, nombre, tipo_terreno, nivel_peligrosidad):
        self.codigo = _entero_valido(codigo, "codigo", minimo=1)
        self.nombre = _texto_valido(nombre, "nombre")
        self.tipo_terreno = _texto_valido(tipo_terreno, "tipo_terreno")
        self.nivel_peligrosidad = _entero_valido(nivel_peligrosidad, "nivel_peligrosidad", minimo=1, maximo=10)

    def __str__(self):
        return (
            f"Sector #{self.codigo} - {self.nombre} | "
            f"Terreno: {self.tipo_terreno} | "
            f"Peligrosidad: {self.nivel_peligrosidad}/10"
        )


class NodoSector:
    def __init__(self, sector):
        self.dato = sector
        self.izquierdo = None
        self.derecho = None


class ArbolSectores:
    def __init__(self):
        self.raiz = None

    def esta_vacio(self):
        return self.raiz is None

    def insertar(self, sector):
        if not isinstance(sector, SectorArena):
            raise TypeError("Se esperaba un objeto SectorArena.")
        self.raiz, insertado = self._insertar_rec(self.raiz, sector)
        if not insertado:
            print(f"Error: ya existe un sector con el código #{sector.codigo}.")
        return insertado

    def _insertar_rec(self, nodo, sector):
        if nodo is None:
            return NodoSector(sector), True
        if sector.codigo < nodo.dato.codigo:
            nodo.izquierdo, insertado = self._insertar_rec(nodo.izquierdo, sector)
            return nodo, insertado
        if sector.codigo > nodo.dato.codigo:
            nodo.derecho, insertado = self._insertar_rec(nodo.derecho, sector)
            return nodo, insertado
        return nodo, False

    def buscar_por_codigo(self, codigo):
        if self.esta_vacio():
            print(f"El árbol está vacío. No se encontró el sector #{codigo}.")
            return None

        sector = self._buscar_rec(self.raiz, codigo)
        if sector is None:
            print(f"No existe ningún sector con el código #{codigo}.")
        else:
            print(f"Encontrado -> {sector}")
        return sector

    def _buscar_rec(self, nodo, codigo):
        if nodo is None:
            return None
        if codigo == nodo.dato.codigo:
            return nodo.dato
        if codigo < nodo.dato.codigo:
            return self._buscar_rec(nodo.izquierdo, codigo)
        return self._buscar_rec(nodo.derecho, codigo)

    def mostrar_inorden(self):
        if self.esta_vacio():
            print("Recorrido inorden: el árbol está vacío.")
            return
        print("Recorrido inorden (códigos ordenados):")
        self._inorden_rec(self.raiz)
        print()

    def _inorden_rec(self, nodo):
        if nodo is not None:
            self._inorden_rec(nodo.izquierdo)
            print(f"  [{nodo.dato.codigo}] {nodo.dato.nombre}")
            self._inorden_rec(nodo.derecho)

    def mostrar_preorden(self):
        if self.esta_vacio():
            print("Recorrido preorden: el árbol está vacío.")
            return
        print("Recorrido preorden (raíz - izquierda - derecha):")
        self._preorden_rec(self.raiz)
        print()

    def _preorden_rec(self, nodo):
        if nodo is not None:
            print(f"  [{nodo.dato.codigo}] {nodo.dato.nombre}")
            self._preorden_rec(nodo.izquierdo)
            self._preorden_rec(nodo.derecho)

    def contar_hojas(self):
        cantidad = self._contar_hojas_rec(self.raiz)
        print(f"Cantidad de nodos hoja en el árbol: {cantidad}")
        return cantidad

    def _contar_hojas_rec(self, nodo):
        if nodo is None:
            return 0
        if nodo.izquierdo is None and nodo.derecho is None:
            return 1
        return self._contar_hojas_rec(nodo.izquierdo) + self._contar_hojas_rec(nodo.derecho)

    def informar_minimo_y_maximo(self):
        if self.esta_vacio():
            print("El árbol está vacío. No hay sector mínimo ni máximo.")
            return None, None

        actual_min = self.raiz
        while actual_min.izquierdo is not None:
            actual_min = actual_min.izquierdo

        actual_max = self.raiz
        while actual_max.derecho is not None:
            actual_max = actual_max.derecho

        print(f"Sector con código mínimo -> {actual_min.dato}")
        print(f"Sector con código máximo -> {actual_max.dato}")
        return actual_min.dato, actual_max.dato


if __name__ == "__main__":
    mapa = ArbolSectores()

    print("--- Pruebas con árbol vacío ---")
    mapa.mostrar_inorden()
    mapa.mostrar_preorden()
    mapa.buscar_por_codigo(50)
    mapa.contar_hojas()
    mapa.informar_minimo_y_maximo()

    print("\n--- Prueba con un único nodo (raíz es hoja, min y max) ---")
    mapa.insertar(SectorArena(50, "Cornucopia", "Llanura", 9))
    mapa.mostrar_inorden()
    mapa.contar_hojas()
    mapa.informar_minimo_y_maximo()

    print("\n--- Inserción de múltiples sectores y validación de duplicados ---")
    for s in [
        SectorArena(30, "Bosque Norte", "Bosque denso", 5),
        SectorArena(70, "Lago Central", "Acuático", 6),
        SectorArena(20, "Colina Oeste", "Rocoso", 4),
        SectorArena(40, "Arroyo Claro", "Humedal", 3),
        SectorArena(60, "Pantano Sur", "Pantanoso", 8),
        SectorArena(80, "Acantilado Este", "Montañoso", 9),
    ]:
        mapa.insertar(s)

    # Intento de código duplicado
    mapa.insertar(SectorArena(30, "Sector Duplicado", "Bosque", 2))

    print("\n--- Recorridos ---")
    mapa.mostrar_inorden()
    mapa.mostrar_preorden()

    print("--- Búsquedas, hojas y extremos ---")
    mapa.buscar_por_codigo(40)
    mapa.buscar_por_codigo(99)
    mapa.contar_hojas()
    mapa.informar_minimo_y_maximo()