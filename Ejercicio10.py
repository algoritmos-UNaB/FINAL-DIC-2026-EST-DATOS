# Ejercicio 10 -- La estrategia final **Estructuras integradas: Lista, pila y cola**

ELIMINACION = "eliminacion"


class Tributo:
    def __init__(self, identificador, nombre, distrito, puntaje):
        self.identificador = identificador
        self.nombre = nombre
        self.distrito = distrito
        self.puntaje = puntaje

    def __str__(self):
        return (f"[{self.identificador}] {self.nombre} | "
                f"Distrito {self.distrito} | Puntaje: {self.puntaje}")


class Acontecimiento:
    def __init__(self, codigo, id_tributo, descripcion, tipo):
        self.codigo = codigo
        self.id_tributo = id_tributo
        self.descripcion = descripcion
        self.tipo = tipo


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaActivos:
    def __init__(self):
        self.cabeza = None

    def buscar(self, identificador):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.identificador == identificador:
                return actual.dato
            actual = actual.siguiente
        return None

    def agregar(self, tributo):
        nuevo = Nodo(tributo)
        if self.cabeza is None:
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    def quitar(self, identificador):
        """Quita y devuelve el tributo, o None si no está."""
        anterior = None
        actual = self.cabeza
        while actual is not None:
            if actual.dato.identificador == identificador:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return actual.dato
            anterior = actual
            actual = actual.siguiente
        return None


class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, dato):
        nuevo = Nodo(dato)
        if self.esta_vacia():
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo

    def desencolar(self):
        if self.esta_vacia():
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return dato


class Pila:
    def __init__(self):
        self.tope = None

    def esta_vacia(self):
        return self.tope is None

    def apilar(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def desapilar(self):
        if self.esta_vacia():
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        return dato


class Juegos:
    def __init__(self):
        self.activos = ListaActivos()
        self.pendientes = Cola()
        self.eliminados = Pila()

    def _fue_eliminado(self, identificador):
        actual = self.eliminados.tope
        while actual is not None:
            if actual.dato.identificador == identificador:
                return True
            actual = actual.siguiente
        return False

    # a) Registrar tributo
    def registrar_tributo(self, tributo):
        """Rechaza identificadores activos o ya eliminados."""
        ident = tributo.identificador
        if self.activos.buscar(ident) or self._fue_eliminado(ident):
            return False
        self.activos.agregar(tributo)
        return True

    # b) Encolar acontecimiento
    def registrar_acontecimiento(self, acontecimiento):
        self.pendientes.encolar(acontecimiento)

    # c) Procesar el próximo
    def procesar(self):
        evento = self.pendientes.desencolar()
        if evento is None:
            print("No hay acontecimientos pendientes.")
            return

        tributo = self.activos.buscar(evento.id_tributo)
        if tributo is None:
            print(f"{evento.codigo} descartado: el tributo "
                  f"{evento.id_tributo} no está activo.")
            return

        print(f"{evento.codigo}: {evento.descripcion} ({tributo.nombre})")
        if evento.tipo.strip().lower() == ELIMINACION:
            self.activos.quitar(tributo.identificador)
            self.eliminados.apilar(tributo)
            print(f"  {tributo.nombre} fue eliminado.")

    # d) Mostrar activos
    def mostrar_activos(self):
        if self.activos.cabeza is None:
            print("No quedan tributos activos.")
        actual = self.activos.cabeza
        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente

    # e) Historial, del más reciente al más antiguo
    def mostrar_eliminados(self):
        if self.eliminados.esta_vacia():
            print("No hay eliminaciones.")
            return
        auxiliar = Pila()
        while not self.eliminados.esta_vacia():
            tributo = self.eliminados.desapilar()
            print(tributo)
            auxiliar.apilar(tributo)
        while not auxiliar.esta_vacia():
            self.eliminados.apilar(auxiliar.desapilar())

    # f) Estado de los Juegos
    def informar_ganador(self):
        primero = self.activos.cabeza
        if primero is None:
            print("No hay tributos activos.")
        elif primero.siguiente is None:
            print(f"Último tributo activo: {primero.dato.nombre}.")
        else:
            print("Los Juegos continúan.")


if __name__ == "__main__":
    juegos = Juegos()
    juegos.registrar_tributo(Tributo(1, "Katniss Everdeen", 12, 95))
    juegos.registrar_tributo(Tributo(2, "Cato", 2, 90))
    juegos.registrar_tributo(Tributo(3, "Rue", 11, 70))

    juegos.registrar_acontecimiento(Acontecimiento("E1", 1, "Encontró agua", "recurso"))
    juegos.registrar_acontecimiento(Acontecimiento("E2", 3, "Emboscada", ELIMINACION))
    juegos.registrar_acontecimiento(Acontecimiento("E3", 3, "Incendio", ELIMINACION))
    juegos.registrar_acontecimiento(Acontecimiento("E4", 2, "Mutos", ELIMINACION))

    juegos.informar_ganador()
    while not juegos.pendientes.esta_vacia():
        juegos.procesar()
    juegos.procesar()                       # cola vacía

    print("\n--- Activos ---")
    juegos.mostrar_activos()
    print("\n--- Eliminados ---")
    juegos.mostrar_eliminados()
    print()
    juegos.informar_ganador()