def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class Distrito:
    def __init__(self, numero_id, nombre, actividad_productiva, habitantes, tributos_historicos):
        self.numero_id = _entero_valido(numero_id, "numero_id", minimo=1)
        self.nombre = _texto_valido(nombre, "nombre")
        self.actividad_productiva = _texto_valido(actividad_productiva, "actividad_productiva")
        self.habitantes = _entero_valido(habitantes, "habitantes", minimo=0)
        self.tributos_historicos = _entero_valido(tributos_historicos, "tributos_historicos", minimo=0)

    def __str__(self):
        return (
            f"Distrito #{self.numero_id} - {self.nombre} | "
            f"Actividad: {self.actividad_productiva} | "
            f"Habitantes: {self.habitantes:,} | "
            f"Tributos históricos: {self.tributos_historicos}"
        )


class NodoDistrito:
    def __init__(self, distrito):
        self.dato = distrito
        self.siguiente = None


class ListaDistritos:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.cabeza is None

    def _existe_id(self, numero_id):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.numero_id == numero_id:
                return True
            actual = actual.siguiente
        return False

    def insertar_final(self, distrito):
        if not isinstance(distrito, Distrito):
            raise TypeError("Se esperaba un objeto Distrito.")
        if self._existe_id(distrito.numero_id):
            print(f"Error: ya existe un distrito con el ID #{distrito.numero_id}.")
            return False

        nuevo = NodoDistrito(distrito)
        if self.esta_vacia():
            self.cabeza = self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamanio += 1
        return True

    def buscar_por_id(self, numero_id):
        if self.esta_vacia():
            print(f"La lista está vacía. No se encontró el distrito #{numero_id}.")
            return None

        actual = self.cabeza
        while actual is not None:
            if actual.dato.numero_id == numero_id:
                print(f"Encontrado -> {actual.dato}")
                return actual.dato
            actual = actual.siguiente

        print(f"No existe ningún distrito con el ID #{numero_id}.")
        return None

    def eliminar_por_id(self, numero_id):
        if self.esta_vacia():
            print(f"No se puede eliminar el distrito #{numero_id}: la lista está vacía.")
            return False

        if self.cabeza.dato.numero_id == numero_id:
            eliminado = self.cabeza.dato
            self.cabeza = self.cabeza.siguiente
            if self.cabeza is None:
                self.cola = None
            self.tamanio -= 1
            print(f"Eliminado: {eliminado.nombre} (ID #{numero_id}).")
            return True

        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.numero_id == numero_id:
                anterior.siguiente = actual.siguiente
                if actual == self.cola:
                    self.cola = anterior
                self.tamanio -= 1
                print(f"Eliminado: {actual.dato.nombre} (ID #{numero_id}).")
                return True
            anterior, actual = actual, actual.siguiente

        print(f"No se pudo eliminar: no existe el distrito #{numero_id}.")
        return False

    def mostrar_todos(self):
        if self.esta_vacia():
            print("No hay distritos registrados.")
            return

        print(f"Distritos de Panem ({self.tamanio} registrados):")
        actual = self.cabeza
        while actual is not None:
            print(f"  - {actual.dato}")
            actual = actual.siguiente

    def distrito_mayor_poblacion(self):
        if self.esta_vacia():
            print("No hay distritos registrados para calcular la mayor población.")
            return None

        mayor = self.cabeza.dato
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.habitantes > mayor.habitantes:
                mayor = actual.dato
            actual = actual.siguiente

        print(f"Mayor población: {mayor.nombre} (ID #{mayor.numero_id}) con {mayor.habitantes:,} habitantes.")
        return mayor


if __name__ == "__main__":
    registro = ListaDistritos()

    print("--- Pruebas con lista vacía ---")
    registro.mostrar_todos()
    registro.buscar_por_id(12)
    registro.eliminar_por_id(12)
    registro.distrito_mayor_poblacion()

    print("\n--- Prueba con un único elemento ---")
    registro.insertar_final(Distrito(12, "Distrito 12", "Minería", 8000, 148))
    registro.mostrar_todos()
    registro.distrito_mayor_poblacion()
    registro.eliminar_por_id(12)
    registro.mostrar_todos()

    print("\n--- Carga de distritos y validaciones ---")
    for d in [
        Distrito(1, "Distrito 1", "Manufactura", 45000, 150),
        Distrito(2, "Distrito 2", "Construcción", 68000, 150),
        Distrito(4, "Distrito 4", "Pesca", 52000, 150),
        Distrito(11, "Distrito 11", "Agricultura", 95000, 148),
        Distrito(12, "Distrito 12", "Minería", 8000, 148),
    ]:
        registro.insertar_final(d)

    registro.insertar_final(Distrito(4, "Distrito Duplicado", "Pesca", 1000, 10))
    registro.mostrar_todos()

    print("\n--- Búsqueda y mayor población ---")
    registro.buscar_por_id(11)
    registro.buscar_por_id(99)
    registro.distrito_mayor_poblacion()

    print("\n--- Eliminaciones ---")
    registro.eliminar_por_id(1)
    registro.eliminar_por_id(4)
    registro.eliminar_por_id(12)
    registro.eliminar_por_id(99)
    registro.mostrar_todos()

    registro.insertar_final(Distrito(13, "Distrito 13", "Energía", 12000, 0))
    registro.mostrar_todos()