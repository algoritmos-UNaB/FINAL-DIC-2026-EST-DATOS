def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class Participante:
    def __init__(self, nombre, edad, distrito, inscripciones=1):
        self.nombre = _texto_valido(nombre, "nombre")
        self.edad = _entero_valido(edad, "edad", minimo=1)
        self.distrito = _entero_valido(distrito, "distrito", minimo=1)
        self.inscripciones = _entero_valido(inscripciones, "inscripciones", minimo=1)

    def clave_orden(self):
        return (self.distrito, self.edad)

    def __str__(self):
        return (
            f"Distrito {self.distrito:02d} | {self.nombre} ({self.edad} años) | "
            f"Inscripciones: {self.inscripciones}"
        )


class NodoParticipante:
    def __init__(self, participante):
        self.dato = participante
        self.siguiente = None


class ListaCosecha:
    def __init__(self):
        self.cabeza = None
        self.tamanio = 0

    def esta_vacia(self):
        return self.cabeza is None

    def _existe_participante(self, nombre, distrito):
        nombre_norm = nombre.strip().lower()
        actual = self.cabeza
        while actual is not None:
            if actual.dato.distrito == distrito and actual.dato.nombre.lower() == nombre_norm:
                return True
            if actual.dato.distrito > distrito:
                break
            actual = actual.siguiente
        return False

    def registrar_participante(self, participante):
        if not isinstance(participante, Participante):
            raise TypeError("Se esperaba un objeto Participante.")
        if self._existe_participante(participante.nombre, participante.distrito):
            print(f"Error: '{participante.nombre}' ya está registrado en el Distrito {participante.distrito}.")
            return False

        nuevo = NodoParticipante(participante)

        # Inserción en lista vacía o al principio
        if self.esta_vacia() or participante.clave_orden() < self.cabeza.dato.clave_orden():
            nuevo.siguiente = self.cabeza
            self.cabeza = nuevo
            self.tamanio += 1
            return True

        # Inserción en el medio o al final
        actual = self.cabeza
        while actual.siguiente is not None and actual.siguiente.dato.clave_orden() <= participante.clave_orden():
            actual = actual.siguiente

        nuevo.siguiente = actual.siguiente
        actual.siguiente = nuevo
        self.tamanio += 1
        return True

    def buscar_por_distrito(self, distrito):
        if self.esta_vacia():
            print(f"La lista está vacía. No hay participantes en el Distrito {distrito}.")
            return 0

        print(f"Participantes del Distrito {distrito}:")
        encontrados = 0
        actual = self.cabeza
        while actual is not None:
            if actual.dato.distrito == distrito:
                print(f"  - {actual.dato}")
                encontrados += 1
            elif actual.dato.distrito > distrito:
                break
            actual = actual.siguiente

        if encontrados == 0:
            print(f"  No se encontraron participantes para el Distrito {distrito}.")
        return encontrados

    def buscar_participante(self, nombre, distrito):
        if self.esta_vacia():
            print(f"La lista está vacía. No se encontró a '{nombre}'.")
            return None

        nombre_norm = nombre.strip().lower()
        actual = self.cabeza
        while actual is not None:
            if actual.dato.distrito == distrito and actual.dato.nombre.lower() == nombre_norm:
                print(f"Encontrado -> {actual.dato}")
                return actual.dato
            if actual.dato.distrito > distrito:
                break
            actual = actual.siguiente

        print(f"No se encontró a '{nombre}' en el Distrito {distrito}.")
        return None

    def eliminar_participante(self, nombre, distrito):
        if self.esta_vacia():
            print(f"No se puede eliminar a '{nombre}': la lista está vacía.")
            return False

        nombre_norm = nombre.strip().lower()
        if self.cabeza.dato.distrito == distrito and self.cabeza.dato.nombre.lower() == nombre_norm:
            eliminado = self.cabeza.dato
            self.cabeza = self.cabeza.siguiente
            self.tamanio -= 1
            print(f"Eliminado: {eliminado.nombre} (Distrito {distrito}).")
            return True

        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.distrito == distrito and actual.dato.nombre.lower() == nombre_norm:
                anterior.siguiente = actual.siguiente
                self.tamanio -= 1
                print(f"Eliminado: {actual.dato.nombre} (Distrito {distrito}).")
                return True
            if actual.dato.distrito > distrito:
                break
            anterior, actual = actual, actual.siguiente

        print(f"No se pudo eliminar: '{nombre}' no figura en el Distrito {distrito}.")
        return False

    def contar_multiples_inscripciones(self):
        if self.esta_vacia():
            print("La lista está vacía. Participantes con más de una inscripción: 0.")
            return 0

        contador = 0
        actual = self.cabeza
        while actual is not None:
            if actual.dato.inscripciones > 1:
                contador += 1
            actual = actual.siguiente

        print(f"Participantes con más de una inscripción en la cosecha: {contador}")
        return contador

    def mostrar_todos(self):
        if self.esta_vacia():
            print("No hay participantes registrados en la cosecha.")
            return

        print(f"Padrón de la Cosecha ({self.tamanio} participantes):")
        actual = self.cabeza
        while actual is not None:
            print(f"  - {actual.dato}")
            actual = actual.siguiente


if __name__ == "__main__":
    cosecha = ListaCosecha()

    print("--- Pruebas con lista vacía ---")
    cosecha.mostrar_todos()
    cosecha.buscar_por_distrito(12)
    cosecha.buscar_participante("Katniss", 12)
    cosecha.eliminar_participante("Katniss", 12)
    cosecha.contar_multiples_inscripciones()

    print("\n--- Prueba con un único elemento ---")
    cosecha.registrar_participante(Participante("Katniss", 16, 12, 10))
    cosecha.mostrar_todos()
    cosecha.eliminar_participante("Katniss", 12)
    cosecha.mostrar_todos()

    print("\n--- Inserciones desordenadas (principio, medio y final) ---")
    for p in [
        Participante("Katniss", 16, 12, 10),
        Participante("Tributo_D12", 12, 12, 1),
        Participante("Cato", 18, 2, 1),
        Participante("Tributo_D2", 15, 2, 1),
        Participante("Tributo_D11_A", 12, 11, 3),
        Participante("Tributo_D11_B", 18, 11, 5),
        Participante("Peeta", 16, 12, 4),
        Participante("Tributo_D1", 17, 1, 1),
    ]:
        cosecha.registrar_participante(p)

    cosecha.registrar_participante(Participante("Katniss", 16, 12, 10))
    cosecha.mostrar_todos()

    print("\n--- Búsquedas y conteo ---")
    cosecha.buscar_por_distrito(12)
    cosecha.buscar_por_distrito(5)
    cosecha.buscar_participante("Tributo_D11_A", 11)
    cosecha.buscar_participante("Tributo_D4", 4)
    cosecha.contar_multiples_inscripciones()

    print("\n--- Eliminaciones (principio, medio, final e inexistente) ---")
    cosecha.eliminar_participante("Tributo_D1", 1)
    cosecha.eliminar_participante("Tributo_D11_A", 11)
    cosecha.eliminar_participante("Peeta", 12)
    cosecha.eliminar_participante("Tributo_D4", 12)
    cosecha.mostrar_todos()