def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1, maximo=None):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"El campo '{campo}' debe ser un entero <= {maximo}.")
    return valor


class TributoAlianza:
    def __init__(self, id_tributo, nombre, distrito, nivel_habilidad, estado="activo"):
        self.id_tributo = _entero_valido(id_tributo, "id_tributo", minimo=1)
        self.nombre = _texto_valido(nombre, "nombre")
        self.distrito = _entero_valido(distrito, "distrito", minimo=1)
        self.nivel_habilidad = _entero_valido(nivel_habilidad, "nivel_habilidad", minimo=1, maximo=100)

        estado_norm = _texto_valido(estado, "estado").lower()
        if estado_norm not in ("activo", "eliminado"):
            raise ValueError("El estado debe ser 'activo' o 'eliminado'.")
        self.estado = estado_norm

    def __str__(self):
        return (
            f"ID #{self.id_tributo} | {self.nombre} (Distrito {self.distrito:02d}) | "
            f"Habilidad: {self.nivel_habilidad} | Estado: {self.estado}"
        )


class NodoAlianza:
    def __init__(self, tributo):
        self.dato = tributo
        self.anterior = None
        self.siguiente = None


class ListaAlianza:
    def __init__(self, nombre_alianza="Alianza"):
        self.nombre_alianza = _texto_valido(nombre_alianza, "nombre_alianza")
        self.cabeza = None
        self.cola = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.cabeza is None

    def _existe_id(self, id_tributo):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_tributo == id_tributo:
                return True
            actual = actual.siguiente
        return False

    def incorporar_final(self, tributo):
        if not isinstance(tributo, TributoAlianza):
            raise TypeError("Se esperaba un objeto TributoAlianza.")
        if self._existe_id(tributo.id_tributo):
            print(f"Error: ya existe un integrante con ID #{tributo.id_tributo} en la alianza.")
            return False

        nuevo = NodoAlianza(tributo)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamanio += 1
        return True

    def incorporar_principio(self, tributo):
        if not isinstance(tributo, TributoAlianza):
            raise TypeError("Se esperaba un objeto TributoAlianza.")
        if self._existe_id(tributo.id_tributo):
            print(f"Error: ya existe un integrante con ID #{tributo.id_tributo} en la alianza.")
            return False

        nuevo = NodoAlianza(tributo)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo

        self.tamanio += 1
        return True

    def eliminar_por_id(self, id_tributo):
        if self.esta_vacia():
            print(f"No se puede eliminar el ID #{id_tributo}: la alianza está vacía.")
            return False

        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_tributo == id_tributo:
                # Caso 1: único elemento en la lista
                if actual == self.cabeza and actual == self.cola:
                    self.cabeza = self.cola = None
                # Caso 2: el nodo es la cabeza
                elif actual == self.cabeza:
                    self.cabeza = actual.siguiente
                    self.cabeza.anterior = None
                # Caso 3: el nodo es la cola
                elif actual == self.cola:
                    self.cola = actual.anterior
                    self.cola.siguiente = None
                # Caso 4: nodo intermedio
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior

                self.tamanio -= 1
                print(f"Eliminado de {self.nombre_alianza}: {actual.dato.nombre} (ID #{id_tributo}).")
                return True
            actual = actual.siguiente

        print(f"No se encontró ningún integrante con ID #{id_tributo} en {self.nombre_alianza}.")
        return False

    def mostrar_adelante(self):
        if self.esta_vacia():
            print(f"{self.nombre_alianza} no tiene integrantes.")
            return

        print(f"{self.nombre_alianza} - Primero a último ({self.tamanio} integrantes):")
        actual = self.cabeza
        while actual is not None:
            print(f"  -> {actual.dato}")
            actual = actual.siguiente

    def mostrar_atras(self):
        if self.esta_vacia():
            print(f"{self.nombre_alianza} no tiene integrantes.")
            return

        print(f"{self.nombre_alianza} - Último a primero ({self.tamanio} integrantes):")
        actual = self.cola
        while actual is not None:
            print(f"  <- {actual.dato}")
            actual = actual.anterior

    def buscar_mayor_habilidad(self):
        if self.esta_vacia():
            print(f"No hay integrantes en {self.nombre_alianza} para evaluar habilidades.")
            return None

        mejor = self.cabeza.dato
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.nivel_habilidad > mejor.nivel_habilidad:
                mejor = actual.dato
            actual = actual.siguiente

        print(f"Mayor habilidad en {self.nombre_alianza}: {mejor.nombre} (Nivel {mejor.nivel_habilidad}).")
        return mejor


if __name__ == "__main__":
    alianza = ListaAlianza("Alianza Distrito 12")

    print("--- Pruebas con lista vacía ---")
    alianza.mostrar_adelante()
    alianza.mostrar_atras()
    alianza.eliminar_por_id(1)
    alianza.buscar_mayor_habilidad()

    print("\n--- Prueba con un único elemento ---")
    alianza.incorporar_final(TributoAlianza(12, "Katniss", 12, 92, "activo"))
    alianza.mostrar_adelante()
    alianza.buscar_mayor_habilidad()
    alianza.eliminar_por_id(12)
    alianza.mostrar_adelante()

    print("\n--- Inserciones al principio y al final ---")
    alianza.incorporar_final(TributoAlianza(12, "Katniss", 12, 92, "activo"))
    alianza.incorporar_final(TributoAlianza(13, "Peeta", 12, 74, "activo"))
    alianza.incorporar_principio(TributoAlianza(2, "Cato", 2, 95, "activo"))
    alianza.incorporar_final(TributoAlianza(11, "Tributo_D11", 11, 80, "eliminado"))
    alianza.incorporar_principio(TributoAlianza(1, "Tributo_D1", 1, 85, "activo"))

    # Intento de ID duplicado
    alianza.incorporar_final(TributoAlianza(12, "Duplicado", 12, 50))

    alianza.mostrar_adelante()
    alianza.mostrar_atras()

    print("\n--- Mayor nivel de habilidad ---")
    alianza.buscar_mayor_habilidad()

    print("\n--- Eliminaciones (cabeza, cola, medio e inexistente) ---")
    alianza.eliminar_por_id(1)    # cabeza
    alianza.eliminar_por_id(11)   # cola
    alianza.eliminar_por_id(13)   # medio
    alianza.eliminar_por_id(99)   # inexistente

    alianza.mostrar_adelante()
    alianza.mostrar_atras()
    alianza.buscar_mayor_habilidad()