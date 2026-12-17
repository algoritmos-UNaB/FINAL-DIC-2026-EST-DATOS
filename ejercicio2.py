
class Participante:
    def __init__(self, nombre, edad, distrito, inscripciones):
        if str(nombre).strip() == "" or distrito is None:
            raise ValueError("El nombre y el distrito son obligatorios.")
        if edad < 0 or inscripciones < 1:
            raise ValueError(
                "La edad no puede ser negativa y la cantidad de inscripciones debe ser al menos 1."
            )

        self.nombre = nombre
        self.edad = edad
        self.distrito = distrito
        self.inscripciones = inscripciones

    def __str__(self):
        return (
            f"Nombre: {self.nombre} | Edad: {self.edad} | "
            f"Distrito: {self.distrito} | Inscripciones: {self.inscripciones}"
        )


class NodoParticipante:
    def __init__(self, participante):
        self.participante = participante
        self.siguiente = None


class ListaEnlazadaOrdenadaCosecha:
    def __init__(self):
        self.cabeza = None

    def _viene_antes(self, nuevo_p, actual_p):
        # Devuelve True si nuevo_p debe ir antes que actual_p:
        # primero por distrito ascendente, luego por edad ascendente
        if nuevo_p.distrito != actual_p.distrito:
            return nuevo_p.distrito < actual_p.distrito
        return nuevo_p.edad < actual_p.edad

    # a. Registrar un nuevo participante respetando el orden establecido
    def registrar_participante(self, participante):
        if not isinstance(participante, Participante):
            raise TypeError("Debe ingresar un objeto Participante.")

        nuevo = NodoParticipante(participante)

        # Caso: insertar al inicio o en lista vacía
        if self.cabeza is None or self._viene_antes(participante, self.cabeza.participante):
            nuevo.siguiente = self.cabeza
            self.cabeza = nuevo
            return

        # Recorrido para inserción en el medio o al final
        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None and not self._viene_antes(participante, actual.participante):
            anterior = actual
            actual = actual.siguiente

        nuevo.siguiente = actual
        anterior.siguiente = nuevo

    # b. Buscar e informar todos los participantes de un distrito determinado
    def buscar_por_distrito(self, distrito):
        if self.cabeza is None:
            print(f"No hay participantes registrados en la cosecha (Distrito {distrito}).")
            return

        actual = self.cabeza
        encontrados = False
        while actual is not None:
            if actual.participante.distrito == distrito:
                if not encontrados:
                    print(f"Participantes del Distrito {distrito}:")
                    encontrados = True
                print("  -", actual.participante)
            actual = actual.siguiente

        if not encontrados:
            print(f"No se encontraron participantes en el Distrito {distrito}.")

    # c. Buscar un participante por nombre y distrito
    def buscar_por_nombre_y_distrito(self, nombre, distrito):
        actual = self.cabeza
        while actual is not None:
            p = actual.participante
            if p.nombre == nombre and p.distrito == distrito:
                print(f"Participante encontrado: {p}")
                return p
            actual = actual.siguiente

        print(f"No se encontró a '{nombre}' en el Distrito {distrito}.")
        return None

    # d. Eliminar de la lista a un participante identificado por nombre y distrito
    def eliminar_por_nombre_y_distrito(self, nombre, distrito):
        if self.cabeza is None:
            print("La lista de cosecha está vacía.")
            return False

        # Caso: eliminar el primer nodo
        p_cabeza = self.cabeza.participante
        if p_cabeza.nombre == nombre and p_cabeza.distrito == distrito:
            self.cabeza = self.cabeza.siguiente
            print(f"Eliminado '{nombre}' del Distrito {distrito}.")
            return True

        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            p_actual = actual.participante
            if p_actual.nombre == nombre and p_actual.distrito == distrito:
                anterior.siguiente = actual.siguiente
                print(f"Eliminado '{nombre}' del Distrito {distrito}.")
                return True
            anterior = actual
            actual = actual.siguiente

        print(f"No se encontró a '{nombre}' en el Distrito {distrito} para eliminar.")
        return False

    # e. Informar cuántos participantes tienen más de una inscripción en la cosecha
    def contar_mas_de_una_inscripcion(self):
        contador = 0
        actual = self.cabeza
        while actual is not None:
            if actual.participante.inscripciones > 1:
                contador += 1
            actual = actual.siguiente

        print(f"Participantes con más de una inscripción: {contador}")
        return contador

    def mostrar_todos(self):
        if self.cabeza is None:
            print("No hay participantes registrados.")
            return

        actual = self.cabeza
        while actual is not None:
            print(actual.participante)
            actual = actual.siguiente


if __name__ == "__main__":
    cosecha = ListaEnlazadaOrdenadaCosecha()

    
    cosecha.mostrar_todos()
    cosecha.buscar_por_distrito(1)
    cosecha.buscar_por_nombre_y_distrito("Ariana", 1)
    cosecha.eliminar_por_nombre_y_distrito("Ariana", 1)
    cosecha.contar_mas_de_una_inscripcion()

    
    cosecha.registrar_participante(Participante("Ariana", 21, 1, 3))
    cosecha.registrar_participante(Participante("Evelyn", 22, 1, 1))
    cosecha.registrar_participante(Participante("Nicole", 23, 2, 2))
    cosecha.registrar_participante(Participante("Dylan", 24, 2, 1))
    cosecha.registrar_participante(Participante("Zair", 25, 3, 4))
    cosecha.registrar_participante(Participante("Serena", 10, 4, 2))

    print("\n--- Listado ordenado ---")
    cosecha.mostrar_todos()

    
    print("\n--- Búsquedas y estadísticas ---")
    cosecha.buscar_por_distrito(1)
    cosecha.buscar_por_distrito(9)
    cosecha.buscar_por_nombre_y_distrito("Nicole", 2)
    cosecha.buscar_por_nombre_y_distrito("Nicole", 1)
    cosecha.contar_mas_de_una_inscripcion()

    
    print("\n--- Eliminaciones ---")
    cosecha.eliminar_por_nombre_y_distrito("Dylan", 2)
    cosecha.eliminar_por_nombre_y_distrito("Serena", 4)
    cosecha.eliminar_por_nombre_y_distrito("Inexistente", 1)
    cosecha.mostrar_todos()
    cosecha.contar_mas_de_una_inscripcion()