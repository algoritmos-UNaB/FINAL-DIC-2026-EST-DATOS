def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Distrito:
    def __init__(self, numero, nombre, actividad, habitantes, tributos):
        self.numero = validar_entero(numero, "Número", 1)
        self.nombre = validar_texto(nombre, "Nombre")
        self.actividad = validar_texto(actividad, "Actividad")
        self.habitantes = validar_entero(habitantes, "Habitantes", 0)
        self.tributos = validar_entero(tributos, "Tributos", 0)

    def __str__(self):
        return (f"{self.numero} - {self.nombre} | Actividad: {self.actividad} | "
                f"Habitantes: {self.habitantes} | Tributos: {self.tributos}")


class Nodo:
    def __init__(self, info):
        self.info = info
        self.sig = None


class ListaDistritos:
    def __init__(self):
        self.inicio = None

    def insertar(self, distrito):
        if self.buscar(distrito.numero) is not None:
            raise ValueError(f"El distrito {distrito.numero} ya está registrado")
        nodo = Nodo(distrito)
        if self.inicio is None:
            self.inicio = nodo
            return
        actual = self.inicio
        while actual.sig is not None:
            actual = actual.sig
        actual.sig = nodo

    def buscar(self, numero):
        actual = self.inicio
        while actual is not None:
            if actual.info.numero == numero:
                return actual.info
            actual = actual.sig
        return None

    def eliminar(self, numero):
        anterior = None
        actual = self.inicio
        while actual is not None and actual.info.numero != numero:
            anterior = actual
            actual = actual.sig
        if actual is None:
            return None
        if anterior is None:
            self.inicio = actual.sig
        else:
            anterior.sig = actual.sig
        return actual.info

    def mostrar(self):
        if self.inicio is None:
            print("No hay distritos registrados")
        actual = self.inicio
        while actual is not None:
            print(actual.info)
            actual = actual.sig

    def mayor_poblacion(self):
        """Devuelve None si la lista está vacía; si hay empate, el primero registrado."""
        if self.inicio is None:
            return None
        mayor = self.inicio.info
        actual = self.inicio.sig
        while actual is not None:
            if actual.info.habitantes > mayor.habitantes:
                mayor = actual.info
            actual = actual.sig
        return mayor


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    lista = ListaDistritos()
    assert lista.buscar(1) is None
    assert lista.eliminar(1) is None
    assert lista.mayor_poblacion() is None

    uno = Distrito(1, "Lujo", "Joyas", 100, 5)
    dos = Distrito(2, "Albañilería", "Piedra", 300, 5)
    tres = Distrito(3, "Tecnología", "Electrónica", 200, 5)
    for distrito in (uno, dos, tres):
        lista.insertar(distrito)
    assert lista.buscar(3) is tres
    assert lista.mayor_poblacion() is dos
    assert debe_fallar(lista.insertar, uno)
    assert debe_fallar(Distrito, 4, "Pesca", "Pesca", -1, 0)
    assert debe_fallar(Distrito, 4, " ", "Pesca", 1, 0)

    assert lista.eliminar(2) is dos
    assert lista.inicio.sig.info is tres
    assert lista.eliminar(3) is tres
    assert lista.inicio.sig is None
    assert lista.eliminar(1) is uno
    assert lista.inicio is None


def demostrar():
    lista = ListaDistritos()
    lista.insertar(Distrito(4, "Distrito 4", "Pesca", 45000, 150))
    lista.insertar(Distrito(11, "Distrito 11", "Agricultura", 90000, 148))
    lista.insertar(Distrito(12, "Distrito 12", "Minería", 8000, 150))

    print("Distritos registrados:")
    lista.mostrar()
    print("\nBúsqueda del distrito 12:", lista.buscar(12))
    print("Búsqueda del distrito 7:", lista.buscar(7) or "no encontrado")
    print("Mayor población:", lista.mayor_poblacion())
    print("\nEliminado:", lista.eliminar(4))
    print("Distritos restantes:")
    lista.mostrar()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
