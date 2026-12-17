# Ejercicio 7 -- El mapa de la arena **Estructura: Árbol binario de búsqueda**

class Sector:
    def __init__(self, codigo, nombre, terreno, peligrosidad):
        self.codigo = codigo
        self.nombre = nombre
        self.terreno = terreno
        self.peligrosidad = peligrosidad

    def __str__(self):
        return (f"Sector {self.codigo}: {self.nombre} | "
                f"Terreno: {self.terreno} | "
                f"Peligrosidad: {self.peligrosidad}")


class Nodo:
    def __init__(self, sector):
        self.sector = sector
        self.izquierdo = None
        self.derecho = None


class BSTSectores:
    def __init__(self):
        self.raiz = None
    
    def insertar(self, sector):
        """Devuelve False si el código ya existe."""
        if self.buscar(sector.codigo):
            return False
        self.raiz = self._insertar(self.raiz, sector)
        return True

    def _insertar(self, nodo, sector):
        if nodo is None:
            return Nodo(sector)
        if sector.codigo < nodo.sector.codigo:
            nodo.izquierdo = self._insertar(nodo.izquierdo, sector)
        else:
            nodo.derecho = self._insertar(nodo.derecho, sector)
        return nodo
   
    def buscar(self, codigo):
        """Devuelve el Sector encontrado o None."""
        actual = self.raiz
        while actual is not None:
            if codigo == actual.sector.codigo:
                return actual.sector
            if codigo < actual.sector.codigo:
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return None
    
    def inorden(self):
        self._inorden(self.raiz)
        print()

    def _inorden(self, nodo):
        if nodo is not None:
            self._inorden(nodo.izquierdo)
            print(nodo.sector.codigo, end=" ")
            self._inorden(nodo.derecho)
    
    def preorden(self):
        self._preorden(self.raiz)
        print()

    def _preorden(self, nodo):
        if nodo is not None:
            print(nodo.sector.codigo, end=" ")
            self._preorden(nodo.izquierdo)
            self._preorden(nodo.derecho)
    
    def contar_hojas(self):
        return self._contar_hojas(self.raiz)

    def _contar_hojas(self, nodo):
        if nodo is None:
            return 0
        if nodo.izquierdo is None and nodo.derecho is None:
            return 1
        return (self._contar_hojas(nodo.izquierdo) +
                self._contar_hojas(nodo.derecho))
    
    def minimo(self):
        if self.raiz is None:
            return None
        actual = self.raiz
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual.sector

    def maximo(self):
        if self.raiz is None:
            return None
        actual = self.raiz
        while actual.derecho is not None:
            actual = actual.derecho
        return actual.sector


if __name__ == "__main__":
    mapa = BSTSectores()

    for datos in [(50, "Cornucopia", "Pradera", 5), (30, "Lago", "Agua", 2),
                  (70, "Bosque norte", "Bosque", 3), (20, "Cueva", "Rocoso", 2),
                  (40, "Pantano", "Humedal", 4), (60, "Colina", "Montaña", 3),
                  (80, "Desfiladero", "Rocoso", 5)]:
        mapa.insertar(Sector(*datos))

    print("Búsqueda del 40:", mapa.buscar(40) or "No encontrado")
    print("Búsqueda del 99:", mapa.buscar(99) or "No encontrado")

    print("\nInorden:")
    mapa.inorden()
    print("Preorden:")
    mapa.preorden()

    print("\nCantidad de hojas:", mapa.contar_hojas())
    print("Mínimo:", mapa.minimo())
    print("Máximo:", mapa.maximo())