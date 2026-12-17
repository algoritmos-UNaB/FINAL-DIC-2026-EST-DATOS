
class TributoAlianza:
    def __init__(self, identificador, nombre, distrito, habilidad, estado="activo"):
        estado_limpio = str(estado).strip().lower()
        if (
            identificador is None
            or str(nombre).strip() == ""
            or distrito is None
            or estado_limpio not in ("activo", "eliminado")
        ):
            raise ValueError(
                "Identificador, nombre, distrito y estado ('activo' o 'eliminado') son obligatorios y válidos."
            )
        if habilidad < 0:
            raise ValueError("El nivel de habilidad no puede ser negativo.")

        self.identificador = identificador
        self.nombre = nombre
        self.distrito = distrito
        self.habilidad = habilidad
        self.estado = estado_limpio

    def __str__(self):
        return (
            f"ID: {self.identificador} | Nombre: {self.nombre} | "
            f"Distrito: {self.distrito} | Habilidad: {self.habilidad} | "
            f"Estado: {self.estado}"
        )


class NodoDoble:
    def __init__(self, tributo):
        self.tributo = tributo
        self.anterior = None
        self.siguiente = None


class ListaDobleAlianza:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def esta_vacia(self):
        return self.cabeza is None

    # a. Incorporar un tributo al final de la alianza
    def incorporar_final(self, tributo):
        if not isinstance(tributo, TributoAlianza):
            raise TypeError("Debe ingresar un objeto TributoAlianza.")

        nuevo = NodoDoble(tributo)
        if self.esta_vacia():
            self.cabeza = nuevo
            self.cola = nuevo
            return

        nuevo.anterior = self.cola
        self.cola.siguiente = nuevo
        self.cola = nuevo

    # b. Incorporar un tributo al principio de la alianza
    def incorporar_principio(self, tributo):
        if not isinstance(tributo, TributoAlianza):
            raise TypeError("Debe ingresar un objeto TributoAlianza.")

        nuevo = NodoDoble(tributo)
        if self.esta_vacia():
            self.cabeza = nuevo
            self.cola = nuevo
            return

        nuevo.siguiente = self.cabeza
        self.cabeza.anterior = nuevo
        self.cabeza = nuevo

    # c. Eliminar un integrante por su identificador
    def eliminar_por_id(self, identificador):
        if self.esta_vacia():
            print("La alianza está vacía.")
            return False

        actual = self.cabeza
        while actual is not None:
            if actual.tributo.identificador == identificador:
                # Único elemento en la lista
                if actual is self.cabeza and actual is self.cola:
                    self.cabeza = None
                    self.cola = None
                # Primer elemento (cabeza)
                elif actual is self.cabeza:
                    self.cabeza = actual.siguiente
                    self.cabeza.anterior = None
                # Último elemento (cola)
                elif actual is self.cola:
                    self.cola = actual.anterior
                    self.cola.siguiente = None
                # Elemento en el medio
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior

                print(f"Integrante con ID {identificador} eliminado de la alianza.")
                return True

            actual = actual.siguiente

        print(f"No se encontró un integrante con ID {identificador} en la alianza.")
        return False

    # d. Mostrar los integrantes desde el primero hasta el último
    def mostrar_adelante(self):
        if self.esta_vacia():
            print("No hay integrantes en la alianza.")
            return

        print("Integrantes (del primero al último):")
        actual = self.cabeza
        while actual is not None:
            print("  -", actual.tributo)
            actual = actual.siguiente

    # e. Mostrar los integrantes desde el último hasta el primero
    def mostrar_atras(self):
        if self.esta_vacia():
            print("No hay integrantes en la alianza.")
            return

        print("Integrantes (del último al primero):")
        actual = self.cola
        while actual is not None:
            print("  -", actual.tributo)
            actual = actual.anterior

    # f. Buscar el integrante con mayor nivel de habilidad
    def mayor_habilidad(self):
        if self.esta_vacia():
            print("No hay integrantes en la alianza.")
            return None

        mayor = self.cabeza.tributo
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.tributo.habilidad > mayor.habilidad:
                mayor = actual.tributo
            actual = actual.siguiente

        print(f"Integrante con mayor nivel de habilidad: {mayor}")
        return mayor


if __name__ == "__main__":
    alianza = ListaDobleAlianza()

    
    alianza.mostrar_adelante()
    alianza.mostrar_atras()
    alianza.eliminar_por_id(1)
    alianza.mayor_habilidad()

    
    alianza.incorporar_final(TributoAlianza(1, "Ariana", 1, 88, "activo"))
    alianza.incorporar_final(TributoAlianza(2, "Evelyn", 1, 92, "activo"))
    alianza.incorporar_principio(TributoAlianza(3, "Nicole", 2, 85, "activo"))
    alianza.incorporar_final(TributoAlianza(4, "Dylan", 2, 95, "activo"))

    print("\n--- Recorridos de la alianza ---")
    alianza.mostrar_adelante()
    alianza.mostrar_atras()
    alianza.mayor_habilidad()

    
    print("\n--- Eliminaciones en los extremos y medio ---")
    alianza.eliminar_por_id(3)  
    alianza.eliminar_por_id(4)  
    alianza.eliminar_por_id(1)  
    alianza.mostrar_adelante()
    alianza.mostrar_atras()
    alianza.eliminar_por_id(2)  
    alianza.mostrar_adelante()