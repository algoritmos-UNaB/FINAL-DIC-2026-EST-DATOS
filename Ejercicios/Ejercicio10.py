def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class Tributo:
    def __init__(self, id_tributo, nombre, distrito, puntaje_supervivencia):
        self.id_tributo = _entero_valido(id_tributo, "id_tributo", minimo=1)
        self.nombre = _texto_valido(nombre, "nombre")
        self.distrito = _entero_valido(distrito, "distrito", minimo=1)
        if (
            not isinstance(puntaje_supervivencia, (int, float))
            or isinstance(puntaje_supervivencia, bool)
            or puntaje_supervivencia < 0
        ):
            raise ValueError("El puntaje de supervivencia debe ser un número >= 0.")
        self.puntaje_supervivencia = float(puntaje_supervivencia)

    def __str__(self):
        return (
            f"ID #{self.id_tributo} | {self.nombre} (Distrito {self.distrito:02d}) | "
            f"Supervivencia: {self.puntaje_supervivencia:.1f}"
        )


class Acontecimiento:
    def __init__(self, codigo, id_tributo_afectado, descripcion, tipo):
        self.codigo = _texto_valido(codigo, "codigo").upper()
        self.id_tributo_afectado = _entero_valido(id_tributo_afectado, "id_tributo_afectado", minimo=1)
        self.descripcion = _texto_valido(descripcion, "descripcion")
        self.tipo = _texto_valido(tipo, "tipo").lower()

    def __str__(self):
        return (
            f"[{self.codigo}] Tributo ID #{self.id_tributo_afectado} | "
            f"Tipo: {self.tipo} | {self.descripcion}"
        )


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaActivos:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.cabeza is None

    def buscar_por_id(self, id_tributo):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_tributo == id_tributo:
                return actual.dato
            actual = actual.siguiente
        return None

    def agregar(self, tributo):
        if self.buscar_por_id(tributo.id_tributo) is not None:
            print(f"Error: el tributo con ID #{tributo.id_tributo} ya está activo.")
            return False

        nuevo = Nodo(tributo)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamanio += 1
        return True

    def eliminar_por_id(self, id_tributo):
        if self.esta_vacia():
            return None

        if self.cabeza.dato.id_tributo == id_tributo:
            eliminado = self.cabeza.dato
            self.cabeza = self.cabeza.siguiente
            if self.cabeza is None:
                self.cola = None
            self.tamanio -= 1
            return eliminado

        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.id_tributo == id_tributo:
                anterior.siguiente = actual.siguiente
                if actual == self.cola:
                    self.cola = anterior
                self.tamanio -= 1
                return actual.dato
            anterior, actual = actual, actual.siguiente

        return None

    def mostrar(self):
        if self.esta_vacia():
            print("No quedan tributos activos en la arena.")
            return

        print(f"Tributos activos ({self.tamanio}):")
        actual = self.cabeza
        while actual is not None:
            print(f"  - {actual.dato}")
            actual = actual.siguiente


class ColaAcontecimientos:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, acontecimiento):
        nuevo = Nodo(acontecimiento)
        if self.esta_vacia():
            self.frente = self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamanio += 1

    def desencolar(self):
        if self.esta_vacia():
            return None

        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamanio -= 1
        return dato


class PilaEliminados:
    def __init__(self):
        self.tope = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.tope is None

    def apilar(self, tributo):
        nuevo = Nodo(tributo)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamanio += 1

    def desapilar(self):
        if self.esta_vacia():
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamanio -= 1
        return dato

    def mostrar_sin_alterar(self):
        if self.esta_vacia():
            print("El historial de eliminaciones está vacío.")
            return

        print(f"Historial de eliminaciones (más reciente a más antigua - {self.tamanio}):")
        pila_aux = PilaEliminados()
        posicion = 1

        while not self.esta_vacia():
            tributo = self.desapilar()
            print(f"  {posicion}. {tributo}")
            pila_aux.apilar(tributo)
            posicion += 1

        # Restaurar la pila original
        while not pila_aux.esta_vacia():
            self.apilar(pila_aux.desapilar())


class EstrategiaFinal:
    def __init__(self):
        self.activos = ListaActivos()
        self.acontecimientos = ColaAcontecimientos()
        self.eliminados = PilaEliminados()

    def registrar_tributo(self, tributo):
        if not isinstance(tributo, Tributo):
            raise TypeError("Se esperaba un objeto Tributo.")
        return self.activos.agregar(tributo)

    def encolar_acontecimiento(self, acontecimiento):
        if not isinstance(acontecimiento, Acontecimiento):
            raise TypeError("Se esperaba un objeto Acontecimiento.")
        self.acontecimientos.encolar(acontecimiento)

    def procesar_proximo_acontecimiento(self):
        if self.acontecimientos.esta_vacia():
            print("No hay acontecimientos pendientes para procesar.")
            return None

        evento = self.acontecimientos.desencolar()
        print(f"Procesando -> {evento}")

        tributo_activo = self.activos.buscar_por_id(evento.id_tributo_afectado)
        if tributo_activo is None:
            print(
                f"  Aviso: el tributo ID #{evento.id_tributo_afectado} ya no se encuentra activo. "
                f"Acontecimiento descartado sin cambios en las estructuras."
            )
            return evento

        if evento.tipo in ("eliminacion", "eliminación"):
            eliminado = self.activos.eliminar_por_id(evento.id_tributo_afectado)
            if eliminado is not None:
                self.eliminados.apilar(eliminado)
                print(f"  -> {eliminado.nombre} fue eliminado y agregado al historial.")
        else:
            print(f"  -> Acontecimiento registrado para {tributo_activo.nombre} (continúa activo).")

        return evento

    def mostrar_activos(self):
        self.activos.mostrar()

    def mostrar_historial_eliminaciones(self):
        self.eliminados.mostrar_sin_alterar()

    def verificar_estado_juegos(self):
        if self.activos.esta_vacia():
            print("No quedan tributos activos en la arena.")
            return None
        if self.activos.tamanio == 1:
            ganador = self.activos.cabeza.dato
            print(f"¡Fin de los Juegos! Último tributo activo: {ganador.nombre} (Distrito {ganador.distrito}).")
            return ganador

        print(f"Los Juegos continúan: quedan {self.activos.tamanio} tributos activos.")
        return None


if __name__ == "__main__":
    juegos = EstrategiaFinal()

    print("--- Pruebas con estructuras vacías ---")
    juegos.mostrar_activos()
    juegos.mostrar_historial_eliminaciones()
    juegos.procesar_proximo_acontecimiento()
    juegos.verificar_estado_juegos()

    print("\n--- Registro de tributos activos ---")
    juegos.registrar_tributo(Tributo(12, "Katniss", 12, 92.5))
    juegos.registrar_tributo(Tributo(13, "Peeta", 12, 74.0))
    juegos.registrar_tributo(Tributo(2, "Cato", 2, 95.0))
    juegos.registrar_tributo(Tributo(11, "Tributo_D11", 11, 80.0))

    # Intento de ID duplicado
    juegos.registrar_tributo(Tributo(12, "Duplicado", 12, 50.0))

    juegos.mostrar_activos()
    juegos.verificar_estado_juegos()

    print("\n--- Encolado y procesamiento de acontecimientos ---")
    juegos.encolar_acontecimiento(
        Acontecimiento("EV-01", 12, "Obtiene suministros de un patrocinador", "suministro")
    )
    juegos.encolar_acontecimiento(
        Acontecimiento("EV-02", 11, "Cae en una trampa en el sector sur", "eliminacion")
    )
    juegos.encolar_acontecimiento(
        Acontecimiento("EV-03", 11, "Segundo evento sobre tributo ya eliminado", "eliminacion")
    )
    juegos.encolar_acontecimiento(
        Acontecimiento("EV-04", 2, "Derrotado en el enfrentamiento final", "eliminacion")
    )
    juegos.encolar_acontecimiento(
        Acontecimiento("EV-05", 13, "Se retira herido de la arena", "eliminacion")
    )

    # Procesamos todos los eventos en orden FIFO
    while not juegos.acontecimientos.esta_vacia():
        juegos.procesar_proximo_acontecimiento()
        print()

    print("--- Estado final de las tres estructuras ---")
    juegos.mostrar_activos()
    juegos.mostrar_historial_eliminaciones()
    juegos.verificar_estado_juegos()

    # Verificar que la pila original no se perdió al mostrarla
    print("\n--- Verificación de integridad de la pila de eliminados ---")
    juegos.mostrar_historial_eliminaciones()