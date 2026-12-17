def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_rango(valor, campo, minimo, maximo):
    if not isinstance(valor, int) or isinstance(valor, bool) or not (minimo <= valor <= maximo):
        raise ValueError(f"El campo '{campo}' debe ser un entero entre {minimo} y {maximo}.")
    return valor


class PruebaEntrenamiento:
    def __init__(self, codigo, descripcion, nivel_dificultad, puntaje_maximo):
        self.codigo = _texto_valido(codigo, "codigo").upper()
        self.descripcion = _texto_valido(descripcion, "descripcion")
        self.nivel_dificultad = _entero_rango(nivel_dificultad, "nivel_dificultad", 1, 10)
        if not isinstance(puntaje_maximo, (int, float)) or isinstance(puntaje_maximo, bool) or puntaje_maximo <= 0:
            raise ValueError("El puntaje máximo debe ser mayor a 0.")
        self.puntaje_maximo = float(puntaje_maximo)

    def __str__(self):
        return (
            f"[{self.codigo}] {self.descripcion} | "
            f"Dificultad: {self.nivel_dificultad}/10 | "
            f"Puntaje máx.: {self.puntaje_maximo:.1f}"
        )


class NodoPrueba:
    def __init__(self, prueba):
        self.dato = prueba
        self.siguiente = None


class PilaPruebas:
    def __init__(self, nombre_tributo="Tributo"):
        self.nombre_tributo = _texto_valido(nombre_tributo, "nombre_tributo")
        self.tope = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.tope is None

    def apilar(self, prueba):
        if not isinstance(prueba, PruebaEntrenamiento):
            raise TypeError("Se esperaba un objeto PruebaEntrenamiento.")
        nuevo = NodoPrueba(prueba)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamanio += 1

    def desapilar(self, silencioso=False):
        if self.esta_vacia():
            if not silencioso:
                print(f"No hay pruebas pendientes para {self.nombre_tributo}.")
            return None

        prueba = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamanio -= 1
        if not silencioso:
            print(f"Prueba realizada -> {prueba}")
        return prueba

    def consultar_proxima(self):
        if self.esta_vacia():
            print(f"La pila de {self.nombre_tributo} está vacía.")
            return None
        print(f"Próxima prueba -> {self.tope.dato}")
        return self.tope.dato

    def mostrar_pendientes(self):
        if self.esta_vacia():
            print(f"{self.nombre_tributo} no tiene pruebas pendientes.")
            return

        print(f"Pruebas pendientes de {self.nombre_tributo} ({self.tamanio} en pila):")
        pila_aux = PilaPruebas()
        posicion = 1

        while not self.esta_vacia():
            prueba = self.desapilar(silencioso=True)
            print(f"  {posicion}. {prueba}")
            pila_aux.apilar(prueba)
            posicion += 1

        while not pila_aux.esta_vacia():
            self.apilar(pila_aux.desapilar(silencioso=True))

    def contar_dificultad_superior(self, umbral_dificultad):
        if not isinstance(umbral_dificultad, int) or isinstance(umbral_dificultad, bool):
            print("Error: el umbral de dificultad debe ser un número entero.")
            return 0
        if self.esta_vacia():
            print(f"Pila vacía. Pruebas con dificultad superior a {umbral_dificultad}: 0.")
            return 0

        pila_aux = PilaPruebas()
        contador = 0

        while not self.esta_vacia():
            prueba = self.desapilar(silencioso=True)
            if prueba.nivel_dificultad > umbral_dificultad:
                contador += 1
            pila_aux.apilar(prueba)

        while not pila_aux.esta_vacia():
            self.apilar(pila_aux.desapilar(silencioso=True))

        print(f"Pruebas de {self.nombre_tributo} con dificultad superior a {umbral_dificultad}: {contador}")
        return contador


if __name__ == "__main__":
    pila = PilaPruebas("Katniss")

    print("--- Pruebas con pila vacía ---")
    pila.mostrar_pendientes()
    pila.consultar_proxima()
    pila.desapilar()
    pila.contar_dificultad_superior(5)

    print("\n--- Prueba con un único elemento ---")
    pila.apilar(PruebaEntrenamiento("PR-01", "Resistencia física", 4, 10.0))
    pila.consultar_proxima()
    pila.mostrar_pendientes()
    pila.desapilar()
    pila.mostrar_pendientes()

    print("\n--- Apilado múltiple y orden LIFO ---")
    for pr in [
        PruebaEntrenamiento("PR-10", "Orientación y rastreo", 3, 10.0),
        PruebaEntrenamiento("PR-20", "Camuflaje", 6, 12.0),
        PruebaEntrenamiento("PR-30", "Supervivencia básica", 8, 12.0),
        PruebaEntrenamiento("PR-40", "Puntería con arco", 9, 12.0),
    ]:
        pila.apilar(pr)

    pila.mostrar_pendientes()

    print("\n--- Conteo por dificultad e integridad ---")
    pila.contar_dificultad_superior(6)
    pila.contar_dificultad_superior(10)
    pila.consultar_proxima()
    pila.desapilar()
    pila.desapilar()
    pila.mostrar_pendientes()