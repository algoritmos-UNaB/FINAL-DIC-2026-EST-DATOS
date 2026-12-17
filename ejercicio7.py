class SectorArena:
    def __init__(self, codigo, nombre, tipo_terreno, peligrosidad):
        if codigo is None or str(nombre).strip() == "" or str(tipo_terreno).strip() == "":
            raise ValueError("Codigo, nombre y tipo de terreno son obligatorios.")
        if peligrosidad is None or peligrosidad < 0:
            raise ValueError("El nivel de peligrosidad no puede ser negativo.")

        self.codigo = codigo
        self.nombre = nombre
        self.tipo_terreno = tipo_terreno
        self.peligrosidad = peligrosidad

    def __str__(self):
        return (
            f"Codigo: {self.codigo} | Nombre: {self.nombre} | "
            f"Terreno: {self.tipo_terreno} | Peligrosidad: {self.peligrosidad}"
        )


class NodoABB:
    def __init__(self, sector):
        self.sector = sector
        self.izquierdo = None
        self.derecho = None


class ArbolSectoresArena:
    def __init__(self):
        self.raiz = None

    def esta_vacio(self):
        return self.raiz is None

    # a. Insertar un nuevo sector, manteniendo la propiedad del arbol binario de busqueda.
    def insertar(self, sector):
        if not isinstance(sector, SectorArena):
            raise TypeError("Debe ingresar un objeto SectorArena.")

        if self.raiz is None:
            self.raiz = NodoABB(sector)
            print(f"Sector insertado en raiz: {sector}")
            return True

        actual = self.raiz
        while True:
            if sector.codigo < actual.sector.codigo:
                if actual.izquierdo is None:
                    actual.izquierdo = NodoABB(sector)
                    print(f"Sector insertado: {sector}")
                    return True
                actual = actual.izquierdo
            elif sector.codigo > actual.sector.codigo:
                if actual.derecho is None:
                    actual.derecho = NodoABB(sector)
                    print(f"Sector insertado: {sector}")
                    return True
                actual = actual.derecho
            else:
                print(f"Ya existe un sector con el codigo {sector.codigo}. No se inserto.")
                return False

    # b. Buscar un sector por su codigo.
    def buscar_por_codigo(self, codigo):
        actual = self.raiz
        while actual is not None:
            if codigo == actual.sector.codigo:
                print(f"Sector encontrado: {actual.sector}")
                return actual.sector
            elif codigo < actual.sector.codigo:
                actual = actual.izquierdo
            else:
                actual = actual.derecho

        print(f"No se encontro ningun sector con el codigo {codigo}.")
        return None

    # c. Mostrar los codigos de los sectores mediante un recorrido inorden.
    def mostrar_inorden(self):
        if self.esta_vacio():
            print("El mapa de sectores esta vacio.")
            return []

        codigos = []
        self._inorden_recursivo(self.raiz, codigos)
        print("Recorrido inorden (codigos):", " -> ".join(str(c) for c in codigos))
        return codigos

    def _inorden_recursivo(self, nodo, codigos):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, codigos)
            codigos.append(nodo.sector.codigo)
            self._inorden_recursivo(nodo.derecho, codigos)

    # d. Mostrar los codigos mediante un recorrido preorden.
    def mostrar_preorden(self):
        if self.esta_vacio():
            print("El mapa de sectores esta vacio.")
            return []

        codigos = []
        self._preorden_recursivo(self.raiz, codigos)
        print("Recorrido preorden (codigos):", " -> ".join(str(c) for c in codigos))
        return codigos

    def _preorden_recursivo(self, nodo, codigos):
        if nodo is not None:
            codigos.append(nodo.sector.codigo)
            self._preorden_recursivo(nodo.izquierdo, codigos)
            self._preorden_recursivo(nodo.derecho, codigos)

    # e. Calcular la cantidad de nodos hoja del arbol.
    def contar_hojas(self):
        cantidad = self._contar_hojas_recursivo(self.raiz)
        print(f"Cantidad de nodos hoja: {cantidad}")
        return cantidad

    def _contar_hojas_recursivo(self, nodo):
        if nodo is None:
            return 0
        if nodo.izquierdo is None and nodo.derecho is None:
            return 1
        return self._contar_hojas_recursivo(nodo.izquierdo) + self._contar_hojas_recursivo(nodo.derecho)

    # f. Informar el sector con el codigo minimo y el sector con el codigo maximo.
    def informar_min_max(self):
        if self.esta_vacio():
            print("El mapa de sectores esta vacio. No hay minimo ni maximo.")
            return None, None

        actual_min = self.raiz
        while actual_min.izquierdo is not None:
            actual_min = actual_min.izquierdo

        actual_max = self.raiz
        while actual_max.derecho is not None:
            actual_max = actual_max.derecho

        print(f"Sector con codigo minimo: {actual_min.sector}")
        print(f"Sector con codigo maximo: {actual_max.sector}")
        return actual_min.sector, actual_max.sector


if __name__ == "__main__":
    mapa = ArbolSectoresArena()

    
    mapa.mostrar_inorden()
    mapa.mostrar_preorden()
    mapa.contar_hojas()
    mapa.informar_min_max()
    mapa.buscar_por_codigo(50)

   
    print("\n--- Insercion de sectores ---")
    mapa.insertar(SectorArena(50, "Centro", "Pradera abierta", 2))
    mapa.insertar(SectorArena(30, "Bosque Norte", "Bosque denso", 3))
    mapa.insertar(SectorArena(70, "Rio Sur", "Zona humeda", 4))
    mapa.insertar(SectorArena(20, "Cumbres", "Rocoso", 5))
    mapa.insertar(SectorArena(40, "Claro", "Bosque claro", 1))
    mapa.insertar(SectorArena(60, "Pantano", "Pantano", 4))
    mapa.insertar(SectorArena(80, "Costa", "Playa y arrecife", 2))

    
    print("\n--- Recorridos y metricas ---")
    mapa.mostrar_inorden()
    mapa.mostrar_preorden()
    mapa.contar_hojas()
    mapa.informar_min_max()

    print("\n--- Busquedas ---")
    mapa.buscar_por_codigo(40)
    mapa.buscar_por_codigo(99)