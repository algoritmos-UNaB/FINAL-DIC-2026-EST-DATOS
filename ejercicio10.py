def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Tributo:
    def __init__(self, identificador, nombre, distrito, puntaje):
        self.identificador = validar_entero(identificador, "Identificador", 1)
        self.nombre = validar_texto(nombre, "Nombre")
        self.distrito = validar_entero(distrito, "Distrito", 1)
        self.puntaje = validar_entero(puntaje, "Puntaje", 0)

    def __str__(self):
        return (f"{self.identificador} - {self.nombre} | Distrito {self.distrito} | "
                f"Puntaje: {self.puntaje}")


class Acontecimiento:
    """El tipo "eliminación" (con o sin tilde) quita al tributo; los demás solo se informan."""

    def __init__(self, codigo, id_tributo, descripcion, tipo):
        self.codigo = validar_entero(codigo, "Código", 1)
        self.id_tributo = validar_entero(id_tributo, "Identificador del tributo", 1)
        self.descripcion = validar_texto(descripcion, "Descripción")
        self.tipo = validar_texto(tipo, "Tipo").lower()

    def es_eliminacion(self):
        return self.tipo in ("eliminación", "eliminacion")

    def __str__(self):
        return f"Acontecimiento {self.codigo} ({self.tipo}): {self.descripcion}"


class Nodo:
    def __init__(self, info):
        self.info = info
        self.sig = None


class ListaTributos:
    def __init__(self):
        self.inicio = None

    def insertar(self, tributo):
        nodo = Nodo(tributo)
        if self.inicio is None:
            self.inicio = nodo
            return
        actual = self.inicio
        while actual.sig is not None:
            actual = actual.sig
        actual.sig = nodo

    def buscar(self, identificador):
        actual = self.inicio
        while actual is not None:
            if actual.info.identificador == identificador:
                return actual.info
            actual = actual.sig
        return None

    def eliminar(self, identificador):
        anterior = None
        actual = self.inicio
        while actual is not None and actual.info.identificador != identificador:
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
            print("No hay tributos activos")
            return
        actual = self.inicio
        while actual is not None:
            print(actual.info)
            actual = actual.sig


class ColaAcontecimientos:
    def __init__(self):
        self.frente = None
        self.final = None

    def encolar(self, acontecimiento):
        nodo = Nodo(acontecimiento)
        if self.frente is None:
            self.frente = nodo
        else:
            self.final.sig = nodo
        self.final = nodo

    def desencolar(self):
        if self.frente is None:
            return None
        acontecimiento = self.frente.info
        self.frente = self.frente.sig
        if self.frente is None:
            self.final = None
        return acontecimiento


class PilaEliminados:
    def __init__(self):
        self.cima = None

    def apilar(self, tributo):
        nodo = Nodo(tributo)
        nodo.sig = self.cima
        self.cima = nodo

    def contiene(self, identificador):
        actual = self.cima
        while actual is not None:
            if actual.info.identificador == identificador:
                return True
            actual = actual.sig
        return False

    def mostrar(self):
        if self.cima is None:
            print("No hay tributos eliminados")
            return
        actual = self.cima
        while actual is not None:
            print(actual.info)
            actual = actual.sig


class Juegos:
    def __init__(self):
        self.activos = ListaTributos()
        self.acontecimientos = ColaAcontecimientos()
        self.eliminados = PilaEliminados()

    def registrar_tributo(self, tributo):
        if not isinstance(tributo, Tributo):
            raise ValueError("Debe registrar un objeto Tributo")
        identificador = tributo.identificador
        if self.activos.buscar(identificador) is not None or self.eliminados.contiene(identificador):
            raise ValueError(f"El tributo {identificador} ya fue registrado")
        self.activos.insertar(tributo)

    def encolar_acontecimiento(self, acontecimiento):
        if not isinstance(acontecimiento, Acontecimiento):
            raise ValueError("Debe encolar un objeto Acontecimiento")
        self.acontecimientos.encolar(acontecimiento)

    def procesar_acontecimiento(self):
        """Procesa el acontecimiento más antiguo y devuelve un mensaje con el resultado."""
        acontecimiento = self.acontecimientos.desencolar()
        if acontecimiento is None:
            return "No hay acontecimientos pendientes"
        tributo = self.activos.buscar(acontecimiento.id_tributo)
        if tributo is None:
            return f"{acontecimiento}. Sin efecto: el tributo {acontecimiento.id_tributo} no está activo"
        if acontecimiento.es_eliminacion():
            self.eliminados.apilar(self.activos.eliminar(tributo.identificador))
            return f"{acontecimiento}. {tributo.nombre} queda fuera de los Juegos"
        return f"{acontecimiento}. {tributo.nombre} sigue en los Juegos"

    def mostrar_activos(self):
        self.activos.mostrar()

    def mostrar_eliminados(self):
        self.eliminados.mostrar()

    def informar_ultimo_activo(self):
        primero = self.activos.inicio
        if primero is None:
            return "No quedan tributos activos"
        if primero.sig is None:
            return f"Último tributo activo: {primero.info}"
        return "Los Juegos continúan"


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    juegos = Juegos()
    assert juegos.procesar_acontecimiento() == "No hay acontecimientos pendientes"
    assert juegos.informar_ultimo_activo() == "No quedan tributos activos"

    katniss = Tributo(1, "Katniss", 12, 95)
    cato = Tributo(2, "Cato", 2, 90)
    rue = Tributo(3, "Rue", 11, 70)
    for tributo in (katniss, cato, rue):
        juegos.registrar_tributo(tributo)
    assert debe_fallar(juegos.registrar_tributo, katniss)
    assert juegos.informar_ultimo_activo() == "Los Juegos continúan"

    juegos.encolar_acontecimiento(Acontecimiento(1, 1, "Quemadura", "Herida"))
    juegos.encolar_acontecimiento(Acontecimiento(2, 3, "Lanza", "Eliminación"))
    juegos.encolar_acontecimiento(Acontecimiento(3, 3, "Trampa", "eliminacion"))
    juegos.encolar_acontecimiento(Acontecimiento(4, 2, "Mutos", "ELIMINACION"))

    juegos.procesar_acontecimiento()
    assert juegos.activos.buscar(1) is katniss
    assert juegos.eliminados.cima is None

    juegos.procesar_acontecimiento()
    assert juegos.activos.buscar(3) is None
    assert juegos.eliminados.cima.info is rue

    assert "no está activo" in juegos.procesar_acontecimiento()
    assert juegos.eliminados.cima.sig is None

    juegos.procesar_acontecimiento()
    assert juegos.eliminados.cima.info is cato
    assert juegos.eliminados.cima.sig.info is rue
    assert juegos.acontecimientos.frente is None and juegos.acontecimientos.final is None
    assert "Katniss" in juegos.informar_ultimo_activo()
    assert debe_fallar(juegos.registrar_tributo, rue)

    juegos.encolar_acontecimiento(Acontecimiento(5, 1, "Bayas", "eliminación"))
    juegos.procesar_acontecimiento()
    assert juegos.activos.inicio is None
    assert juegos.informar_ultimo_activo() == "No quedan tributos activos"


def demostrar():
    juegos = Juegos()
    juegos.registrar_tributo(Tributo(1, "Katniss", 12, 95))
    juegos.registrar_tributo(Tributo(2, "Cato", 2, 90))
    juegos.registrar_tributo(Tributo(3, "Rue", 11, 70))

    juegos.encolar_acontecimiento(Acontecimiento(1, 1, "Recibe un paracaídas", "patrocinio"))
    juegos.encolar_acontecimiento(Acontecimiento(2, 3, "Cae en una emboscada", "eliminación"))
    juegos.encolar_acontecimiento(Acontecimiento(3, 3, "Recibe alimentos", "patrocinio"))
    juegos.encolar_acontecimiento(Acontecimiento(4, 2, "Ataque de mutos", "eliminación"))

    print("Tributos activos:")
    juegos.mostrar_activos()
    print(juegos.informar_ultimo_activo())
    print("\nProcesamiento:")
    for _ in range(5):
        print(juegos.procesar_acontecimiento())
    print("\nTributos activos:")
    juegos.mostrar_activos()
    print("\nHistorial de eliminaciones:")
    juegos.mostrar_eliminados()
    print("\n" + juegos.informar_ultimo_activo())


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
