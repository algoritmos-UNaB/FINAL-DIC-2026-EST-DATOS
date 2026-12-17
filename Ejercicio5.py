# Ejercicio 5 -- Alianzas en la arena **Estructura: Lista doblemente enlazada**


class Tributo:
    def __init__(self, identificador, nombre, distrito, habilidad, estado="activo"):
        self.identificador = identificador
        self.nombre = nombre
        self.distrito = distrito
        self.habilidad = habilidad
        self.estado = estado

    def __str__(self):
        return (f"[{self.identificador}] {self.nombre} | Distrito {self.distrito} | "
                f"Habilidad: {self.habilidad} | Estado: {self.estado}")


class Nodo:
    def __init__(self, tributo):
        self.tributo = tributo
        self.anterior = None
        self.siguiente = None


class Alianza:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def esta_vacia(self):
        return self.cabeza is None

    def _buscar_nodo(self, identificador):
        actual = self.cabeza
        while actual is not None:
            if actual.tributo.identificador == identificador:
                return actual
            actual = actual.siguiente
        return None
    
    def agregar_al_final(self, tributo):
        """Devuelve False si el identificador ya está en la alianza."""
        if self._buscar_nodo(tributo.identificador):
            return False
        nuevo = Nodo(tributo)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        return True
    
    def agregar_al_principio(self, tributo):
        """Devuelve False si el identificador ya está en la alianza."""
        if self._buscar_nodo(tributo.identificador):
            return False
        nuevo = Nodo(tributo)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo
        return True
    
    def eliminar(self, identificador):
        """Devuelve True si se eliminó y False si no se encontró."""
        nodo = self._buscar_nodo(identificador)
        if nodo is None:
            return False

        if nodo.anterior is None:        # era la cabeza
            self.cabeza = nodo.siguiente
        else:
            nodo.anterior.siguiente = nodo.siguiente

        if nodo.siguiente is None:       # era la cola
            self.cola = nodo.anterior
        else:
            nodo.siguiente.anterior = nodo.anterior
        return True
    
    def mostrar_adelante(self):
        if self.esta_vacia():
            print("La alianza no tiene integrantes.")
            return
        actual = self.cabeza
        while actual is not None:
            print(actual.tributo)
            actual = actual.siguiente
    
    def mostrar_atras(self):
        if self.esta_vacia():
            print("La alianza no tiene integrantes.")
            return
        actual = self.cola
        while actual is not None:
            print(actual.tributo)
            actual = actual.anterior
    
    def mayor_habilidad(self):
        """En caso de empate, devuelve el primero de la lista."""
        if self.esta_vacia():
            return None
        mejor = self.cabeza.tributo
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.tributo.habilidad > mejor.habilidad:
                mejor = actual.tributo
            actual = actual.siguiente
        return mejor


if __name__ == "__main__":
    alianza = Alianza()

    alianza.agregar_al_final(Tributo(1, "Martin Sanchez", 12, 95))
    alianza.agregar_al_final(Tributo(2, "Micaela Ortiz", 12, 70))
    alianza.agregar_al_final(Tributo(3, "Fausto Keb", 4, 98))
    alianza.agregar_al_principio(Tributo(4, "Mi Perro", 11, 75))

    print("--- Del primero al último ---")
    alianza.mostrar_adelante()

    print("\n--- Del último al primero ---")
    alianza.mostrar_atras()

    print("\n--- Mayor habilidad ---")
    print(alianza.mayor_habilidad())

    for identificador, caso in [(1, "medio"), (4, "cabeza"),
                                (3, "cola"), (2, "único elemento")]:
        print(f"\n--- Eliminar {identificador} ({caso}) ---")
        alianza.eliminar(identificador)
        alianza.mostrar_adelante()
        print("  (al revés)")
        alianza.mostrar_atras()