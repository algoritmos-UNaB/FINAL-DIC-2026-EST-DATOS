def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Sector:
    def __init__(self, codigo, nombre, terreno, peligrosidad):
        self.codigo = validar_entero(codigo, "Código", 1)
        self.nombre = validar_texto(nombre, "Nombre")
        self.terreno = validar_texto(terreno, "Terreno")
        self.peligrosidad = validar_entero(peligrosidad, "Peligrosidad", 0)

    def __str__(self):
        return (f"Sector {self.codigo} | {self.nombre} | Terreno: {self.terreno} | "
                f"Peligrosidad: {self.peligrosidad}")


class NodoArbol:
    def __init__(self, info):
        self.info = info
        self.izq = None
        self.der = None


class ArbolSectores:
    def __init__(self):
        self.raiz = None

    def insertar(self, sector):
        if not isinstance(sector, Sector):
            raise ValueError("Debe insertar un objeto Sector")
        self.raiz = self._insertar(self.raiz, sector)

    def _insertar(self, nodo, sector):
        if nodo is None:
            return NodoArbol(sector)
        if sector.codigo == nodo.info.codigo:
            raise ValueError(f"El sector {sector.codigo} ya existe")
        if sector.codigo < nodo.info.codigo:
            nodo.izq = self._insertar(nodo.izq, sector)
        else:
            nodo.der = self._insertar(nodo.der, sector)
        return nodo

    def buscar(self, codigo):
        validar_entero(codigo, "Código", 1)
        actual = self.raiz
        while actual is not None and actual.info.codigo != codigo:
            if codigo < actual.info.codigo:
                actual = actual.izq
            else:
                actual = actual.der
        if actual is None:
            return None
        return actual.info

    def inorden(self):
        """Devuelve los códigos en una lista auxiliar, de menor a mayor."""
        codigos = []
        self._inorden(self.raiz, codigos)
        return codigos

    def _inorden(self, nodo, codigos):
        if nodo is not None:
            self._inorden(nodo.izq, codigos)
            codigos.append(nodo.info.codigo)
            self._inorden(nodo.der, codigos)

    def preorden(self):
        """Devuelve los códigos en una lista auxiliar, cada raíz antes que sus hijos."""
        codigos = []
        self._preorden(self.raiz, codigos)
        return codigos

    def _preorden(self, nodo, codigos):
        if nodo is not None:
            codigos.append(nodo.info.codigo)
            self._preorden(nodo.izq, codigos)
            self._preorden(nodo.der, codigos)

    def contar_hojas(self):
        return self._contar_hojas(self.raiz)

    def _contar_hojas(self, nodo):
        if nodo is None:
            return 0
        if nodo.izq is None and nodo.der is None:
            return 1
        return self._contar_hojas(nodo.izq) + self._contar_hojas(nodo.der)

    def minimo(self):
        if self.raiz is None:
            return None
        actual = self.raiz
        while actual.izq is not None:
            actual = actual.izq
        return actual.info

    def maximo(self):
        if self.raiz is None:
            return None
        actual = self.raiz
        while actual.der is not None:
            actual = actual.der
        return actual.info


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    arbol = ArbolSectores()
    assert arbol.buscar(1) is None
    assert arbol.inorden() == [] and arbol.preorden() == []
    assert arbol.contar_hojas() == 0
    assert arbol.minimo() is None and arbol.maximo() is None

    arbol.insertar(Sector(45, "Cornucopia", "Llanura", 10))
    assert arbol.contar_hojas() == 1
    assert arbol.minimo() is arbol.maximo()

    for codigo in (11, 85, 1, 185, 121, 44):
        arbol.insertar(Sector(codigo, f"Sector {codigo}", "Bosque", 5))
    assert arbol.inorden() == [1, 11, 44, 45, 85, 121, 185]
    assert arbol.preorden() == [45, 11, 1, 44, 85, 185, 121]
    assert arbol.contar_hojas() == 3
    assert arbol.minimo().codigo == 1 and arbol.maximo().codigo == 185
    assert arbol.buscar(44).codigo == 44
    assert arbol.buscar(99) is None
    assert debe_fallar(arbol.insertar, Sector(44, "Repetido", "Bosque", 1))
    assert len(arbol.inorden()) == 7
    assert debe_fallar(Sector, "12", "Lago", "Agua", 1)


def demostrar():
    arbol = ArbolSectores()
    arbol.insertar(Sector(50, "Cornucopia", "Llanura", 10))
    arbol.insertar(Sector(30, "Bosque norte", "Bosque", 6))
    arbol.insertar(Sector(70, "Lago", "Agua", 4))
    arbol.insertar(Sector(20, "Cuevas", "Montaña", 7))
    arbol.insertar(Sector(40, "Pantano", "Barro", 8))

    print("Inorden:", arbol.inorden())
    print("Preorden:", arbol.preorden())
    print("Hojas:", arbol.contar_hojas())
    print("Código mínimo:", arbol.minimo())
    print("Código máximo:", arbol.maximo())
    print("Búsqueda del 40:", arbol.buscar(40))
    print("Búsqueda del 99:", arbol.buscar(99) or "no encontrado")


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
