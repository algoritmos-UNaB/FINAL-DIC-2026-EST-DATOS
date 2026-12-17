def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class SolicitudSuministro:
    def __init__(self, numero_solicitud, tributo, tipo_suministro, cantidad, estado="Pendiente"):
        self.numero_solicitud = _entero_valido(numero_solicitud, "numero_solicitud", minimo=1)
        self.tributo = _texto_valido(tributo, "tributo")
        self.tipo_suministro = _texto_valido(tipo_suministro, "tipo_suministro")
        self.cantidad = _entero_valido(cantidad, "cantidad", minimo=1)
        self.estado = _texto_valido(estado, "estado")

    def __str__(self):
        return (
            f"Solicitud #{self.numero_solicitud} | Tributo: {self.tributo} | "
            f"Suministro: {self.tipo_suministro} (x{self.cantidad}) | "
            f"Estado: {self.estado}"
        )


class NodoSolicitud:
    def __init__(self, solicitud):
        self.dato = solicitud
        self.siguiente = None


class ColaSuministros:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.frente is None

    def _existe_numero(self, numero_solicitud):
        actual = self.frente
        while actual is not None:
            if actual.dato.numero_solicitud == numero_solicitud:
                return True
            actual = actual.siguiente
        return False

    def encolar(self, solicitud):
        if not isinstance(solicitud, SolicitudSuministro):
            raise TypeError("Se esperaba un objeto SolicitudSuministro.")
        if self._existe_numero(solicitud.numero_solicitud):
            print(f"Error: ya existe la solicitud #{solicitud.numero_solicitud} en la cola.")
            return False

        nuevo = NodoSolicitud(solicitud)
        if self.esta_vacia():
            self.frente = self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

        self.tamanio += 1
        return True

    def atender_solicitud(self):
        if self.esta_vacia():
            print("No hay solicitudes pendientes para atender.")
            return None

        solicitud = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None

        self.tamanio -= 1
        solicitud.estado = "Atendida"
        print(f"Atendiendo -> {solicitud}")
        return solicitud

    def consultar_proxima(self):
        if self.esta_vacia():
            print("La cola está vacía. No hay próxima solicitud.")
            return None
        print(f"Próxima solicitud -> {self.frente.dato}")
        return self.frente.dato

    def mostrar_pendientes(self):
        if self.esta_vacia():
            print("No hay solicitudes pendientes en el depósito.")
            return

        print(f"Solicitudes pendientes ({self.tamanio} en cola):")
        actual = self.frente
        posicion = 1
        while actual is not None:
            print(f"  {posicion}. {actual.dato}")
            actual = actual.siguiente
            posicion += 1

    def contar_por_tributo(self, nombre_tributo):
        if not isinstance(nombre_tributo, str) or not nombre_tributo.strip():
            print("Error: el nombre del tributo no puede estar vacío.")
            return 0
        if self.esta_vacia():
            print(f"La cola está vacía. Solicitudes de '{nombre_tributo}': 0.")
            return 0

        tributo_norm = nombre_tributo.strip().lower()
        contador = 0
        actual = self.frente
        while actual is not None:
            if actual.dato.tributo.lower() == tributo_norm:
                contador += 1
            actual = actual.siguiente

        print(f"Solicitudes pendientes correspondientes a '{nombre_tributo.strip()}': {contador}")
        return contador


if __name__ == "__main__":
    deposito = ColaSuministros()

    print("--- Pruebas con cola vacía ---")
    deposito.mostrar_pendientes()
    deposito.consultar_proxima()
    deposito.atender_solicitud()
    deposito.contar_por_tributo("Katniss")

    print("\n--- Prueba con un único elemento y vaciado ---")
    deposito.encolar(SolicitudSuministro(100, "Peeta", "Botiquín", 1))
    deposito.consultar_proxima()
    deposito.mostrar_pendientes()
    deposito.atender_solicitud()
    deposito.mostrar_pendientes()

    print("\n--- Encolado múltiple y orden FIFO ---")
    for sol in [
        SolicitudSuministro(101, "Katniss", "Agua", 2),
        SolicitudSuministro(102, "Tributo_D4", "Cuerda", 1),
        SolicitudSuministro(103, "Katniss", "Alimentos", 1),
        SolicitudSuministro(104, "Cato", "Manta térmica", 2),
        SolicitudSuministro(105, "Katniss", "Flechas", 10),
    ]:
        deposito.encolar(sol)

    deposito.encolar(SolicitudSuministro(102, "Tributo_D2", "Brújula", 1))
    deposito.mostrar_pendientes()

    print("\n--- Consulta, conteo y atención ---")
    deposito.consultar_proxima()
    deposito.contar_por_tributo("Katniss")
    deposito.contar_por_tributo("Tributo_D11")
    deposito.atender_solicitud()
    deposito.atender_solicitud()
    deposito.mostrar_pendientes()
    deposito.contar_por_tributo("Katniss")