def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_rango(valor, campo, minimo, maximo=None):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"El campo '{campo}' debe ser un entero <= {maximo}.")
    return valor


class Acontecimiento:
    def __init__(self, codigo, sector, descripcion, nivel_riesgo):
        self.codigo = _texto_valido(codigo, "codigo").upper()
        self.sector = _texto_valido(sector, "sector")
        self.descripcion = _texto_valido(descripcion, "descripcion")
        self.nivel_riesgo = _entero_rango(nivel_riesgo, "nivel_riesgo", 1, 5)

    def __str__(self):
        return (
            f"[{self.codigo}] Sector: {self.sector} | "
            f"{self.descripcion} | Riesgo: {self.nivel_riesgo}/5"
        )


class NodoAcontecimiento:
    def __init__(self, acontecimiento):
        self.dato = acontecimiento
        self.siguiente = None


class ColaCircularAcontecimientos:
    def __init__(self, capacidad_maxima=5):
        self.capacidad_maxima = _entero_rango(capacidad_maxima, "capacidad_maxima", 1)
        self.frente = None
        self.final = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.frente is None

    def esta_llena(self):
        return self.tamanio == self.capacidad_maxima

    def _existe_codigo(self, codigo):
        if self.esta_vacia():
            return False
        codigo_norm = codigo.strip().upper()
        actual = self.frente
        for _ in range(self.tamanio):
            if actual.dato.codigo == codigo_norm:
                return True
            actual = actual.siguiente
        return False

    def registrar(self, acontecimiento):
        if not isinstance(acontecimiento, Acontecimiento):
            raise TypeError("Se esperaba un objeto Acontecimiento.")
        if self.esta_llena():
            print(
                f"Cola llena (capacidad {self.capacidad_maxima}): "
                f"no es posible incorporar [{acontecimiento.codigo}]."
            )
            return False
        if self._existe_codigo(acontecimiento.codigo):
            print(f"Error: ya existe un acontecimiento con código [{acontecimiento.codigo}].")
            return False

        nuevo = NodoAcontecimiento(acontecimiento)
        if self.esta_vacia():
            self.frente = self.final = nuevo
            nuevo.siguiente = self.frente
        else:
            nuevo.siguiente = self.frente
            self.final.siguiente = nuevo
            self.final = nuevo

        self.tamanio += 1
        return True

    def procesar_acontecimiento(self):
        if self.esta_vacia():
            print("No hay acontecimientos pendientes para procesar.")
            return None

        acontecimiento = self.frente.dato
        if self.frente == self.final:
            self.frente = self.final = None
        else:
            self.frente = self.frente.siguiente
            self.final.siguiente = self.frente

        self.tamanio -= 1
        print(f"Procesando -> {acontecimiento}")
        return acontecimiento

    def consultar_proximo(self):
        if self.esta_vacia():
            print("La cola circular está vacía. No hay próximo acontecimiento.")
            return None
        print(f"Próximo acontecimiento -> {self.frente.dato}")
        return self.frente.dato

    def mostrar_pendientes(self):
        if self.esta_vacia():
            print("No hay acontecimientos pendientes en la cola circular.")
            return

        print(f"Acontecimientos pendientes ({self.tamanio}/{self.capacidad_maxima}):")
        actual = self.frente
        for posicion in range(1, self.tamanio + 1):
            print(f"  {posicion}. {actual.dato}")
            actual = actual.siguiente

    def contar_riesgo_alto(self):
        if self.esta_vacia():
            print("Cola vacía. Acontecimientos con riesgo >= 4: 0.")
            return 0

        contador = 0
        actual = self.frente
        for _ in range(self.tamanio):
            if actual.dato.nivel_riesgo >= 4:
                contador += 1
            actual = actual.siguiente

        print(f"Acontecimientos pendientes con nivel de riesgo >= 4: {contador}")
        return contador


if __name__ == "__main__":
    control = ColaCircularAcontecimientos(capacidad_maxima=4)

    print("--- Pruebas con cola circular vacía ---")
    control.mostrar_pendientes()
    control.consultar_proximo()
    control.procesar_acontecimiento()
    control.contar_riesgo_alto()

    print("\n--- Prueba con un único elemento y vaciado ---")
    control.registrar(Acontecimiento("AC-01", "Sector Norte", "Descenso de temperatura", 2))
    control.consultar_proximo()
    control.mostrar_pendientes()
    control.procesar_acontecimiento()
    control.mostrar_pendientes()

    print("\n--- Llenado hasta capacidad máxima y desborde ---")
    eventos = [
        Acontecimiento("AC-10", "Sector Norte", "Tormenta eléctrica", 4),
        Acontecimiento("AC-20", "Sector Bosque", "Incendio forestal", 5),
        Acontecimiento("AC-30", "Sector Lago", "Niebla densa", 3),
        Acontecimiento("AC-40", "Sector Sur", "Derrumbe en colina", 4),
        Acontecimiento("AC-50", "Sector Centro", "Cambio de clima", 2),
    ]
    for ev in eventos:
        control.registrar(ev)

    control.mostrar_pendientes()
    control.contar_riesgo_alto()

    print("\n--- Procesamiento circular y reutilización de espacio ---")
    control.procesar_acontecimiento()
    control.procesar_acontecimiento()
    control.mostrar_pendientes()

    control.registrar(Acontecimiento("AC-50", "Sector Centro", "Cambio de clima", 2))
    control.registrar(Acontecimiento("AC-60", "Sector Oeste", "Alerta de peligro", 5))
    control.mostrar_pendientes()
    control.consultar_proximo()
    control.contar_riesgo_alto()