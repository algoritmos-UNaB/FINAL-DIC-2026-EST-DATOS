# Ejercicio 2 -- La cosecha

class Tributo:
    def __init__(self, nombre, edad, distrito, inscripciones):
        self.nombre = nombre
        self.edad = edad
        self.distrito = distrito
        self.inscripciones = inscripciones

    def __str__(self):
        return (f"{self.nombre} | Distrito {self.distrito} | "
                f"Edad: {self.edad} | Total inscripciones a la cosecha: {self.inscripciones}")


class Nodo:
    def __init__(self, tributo):
        self.tributo = tributo
        self.siguiente = None


class ListaCosecha:
    def __init__(self):
        self.cabeza = None
    
    def registrar(self, tributo):
        """Devuelve False si ya existe ese nombre en ese distrito."""
        if self.buscar(tributo.nombre, tributo.distrito):
            return False

        nuevo = Nodo(tributo)
        clave = (tributo.distrito, tributo.edad)
        anterior = None
        actual = self.cabeza
        
        while (actual is not None and
               (actual.tributo.distrito, actual.tributo.edad) <= clave):
            anterior = actual
            actual = actual.siguiente

        nuevo.siguiente = actual
        if anterior is None:          # inserción al principio
            self.cabeza = nuevo
        else:                         # inserción en el medio o al final
            anterior.siguiente = nuevo
        return True

    
    def mostrar_distrito(self, distrito):
        actual = self.cabeza
        
        while actual is not None and actual.tributo.distrito < distrito:
            actual = actual.siguiente

        encontrado = False
        while actual is not None and actual.tributo.distrito == distrito:
            print(actual.tributo)
            encontrado = True
            actual = actual.siguiente

        if not encontrado:
            print(f"No hay tributos del distrito {distrito}.")

    
    def buscar(self, nombre, distrito):
        """Devuelve el Tributo encontrado o None."""
        actual = self.cabeza
        while actual is not None and actual.tributo.distrito <= distrito:
            p = actual.tributo
            if p.distrito == distrito and p.nombre.lower() == nombre.lower():
                return p
            actual = actual.siguiente
        return None
    
    def eliminar(self, nombre, distrito):
        """Devuelve True si se eliminó y False si no se encontró."""
        anterior = None
        actual = self.cabeza
        while actual is not None and actual.tributo.distrito <= distrito:
            p = actual.tributo
            if p.distrito == distrito and p.nombre.lower() == nombre.lower():
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False
    
    def contar_con_varias_inscripciones(self):
        cantidad = 0
        actual = self.cabeza
        while actual is not None:
            if actual.tributo.inscripciones > 1:
                cantidad += 1
            actual = actual.siguiente
        return cantidad

    def mostrar(self):
        actual = self.cabeza
        while actual is not None:
            print(actual.tributo)
            actual = actual.siguiente


if __name__ == "__main__":
    cosecha = ListaCosecha()

    cosecha.registrar(Tributo("Katniss Everdeen", 16, 12, 20))  # lista vacía
    cosecha.registrar(Tributo("Rue", 12, 11, 1))                # al principio
    cosecha.registrar(Tributo("Gale Hawthorne", 18, 12, 42))    # al final
    cosecha.registrar(Tributo("Primrose Everdeen", 12, 12, 1))  # en el medio
    cosecha.registrar(Tributo("Peeta Mellark", 16, 12, 5))      # edad repetida

    print("--- Lista completa ---")
    cosecha.mostrar()

    print("\n--- Distrito 12 ---")
    cosecha.mostrar_distrito(12)

    print("\n--- Búsqueda de Rue ---")
    print(cosecha.buscar("Rue", 11) or "No encontrado")

    print("\n--- Con más de una inscripción ---")
    print(cosecha.contar_con_varias_inscripciones())

    print("\n--- Eliminación de Primrose ---")
    print("Eliminada" if cosecha.eliminar("Primrose Everdeen", 12) else "No encontrada")
    cosecha.mostrar()
