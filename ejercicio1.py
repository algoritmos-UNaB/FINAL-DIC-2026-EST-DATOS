# Carrera: Programación
# Asignatura: Estructuras de Datos
# Estudiante: Ariana Ortiz Pereira
# Fecha: 16/12/2026

class Distrito:
    def __init__(
        self,
        numero_id,
        nombre,
        actividad_principal,
        habitantes,
        tributos_historicos,
    ):
        # Validaciones
        if (
            numero_id is None
            or str(nombre).strip() == ""
            or str(actividad_principal).strip() == ""
        ):
            raise ValueError(
                "El número identificador, el nombre y la actividad principal son obligatorios."
            )
        if habitantes < 0 or tributos_historicos < 0:
            raise ValueError(
                "La cantidad de habitantes y tributos históricos no puede ser negativa."
            )

        self.numero_id = numero_id
        self.nombre = nombre
        self.actividad_principal = actividad_principal
        self.habitantes = habitantes
        self.tributos_historicos = tributos_historicos

    def __str__(self):
        return (
            f"ID: {self.numero_id} | Nombre: {self.nombre} | "
            f"Actividad: {self.actividad_principal} | Habitantes: {self.habitantes} | "
            f"Tributos históricos: {self.tributos_historicos}"
        )


class NodoDistrito:
    def __init__(self, distrito):
        self.distrito = distrito
        self.siguiente = None


class ListaEnlazadaDistritos:
    def __init__(self):
        self.cabeza = None

    # a. Insertar un nuevo distrito al final de la lista
    def insertar_final(self, distrito):
        if not isinstance(distrito, Distrito):
            raise TypeError("Debe ingresar un objeto Distrito.")

        nuevo = NodoDistrito(distrito)
        if self.cabeza is None:
            self.cabeza = nuevo
            return

        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    # b. Buscar un distrito a partir de su número identificador y mostrar sus datos
    def buscar_por_id(self, numero_id):
        actual = self.cabeza
        while actual is not None:
            if actual.distrito.numero_id == numero_id:
                print(actual.distrito)
                return actual.distrito
            actual = actual.siguiente

        print(f"No se encontró un distrito con ID {numero_id}.")
        return None

    # c. Eliminar un distrito a partir de su número identificador
    def eliminar_por_id(self, numero_id):
        if self.cabeza is None:
            print("La lista está vacía.")
            return False

        # Caso: eliminar la cabeza
        if self.cabeza.distrito.numero_id == numero_id:
            self.cabeza = self.cabeza.siguiente
            print(f"Distrito con ID {numero_id} eliminado.")
            return True

        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.distrito.numero_id == numero_id:
                anterior.siguiente = actual.siguiente
                print(f"Distrito con ID {numero_id} eliminado.")
                return True
            anterior = actual
            actual = actual.siguiente

        print(f"No se encontró un distrito con ID {numero_id} para eliminar.")
        return False

    # d. Mostrar todos los distritos registrados
    def mostrar_todos(self):
        if self.cabeza is None:
            print("No hay distritos registrados.")
            return

        actual = self.cabeza
        while actual is not None:
            print(actual.distrito)
            actual = actual.siguiente

    # e. Informar cuál es el distrito con mayor cantidad de habitantes
    def mayor_habitantes(self):
        if self.cabeza is None:
            print("No hay distritos registrados.")
            return None

        mayor = self.cabeza.distrito
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.distrito.habitantes > mayor.habitantes:
                mayor = actual.distrito
            actual = actual.siguiente

        print(f"Distrito con mayor cantidad de habitantes: {mayor}")
        return mayor


if __name__ == "__main__":
    lista = ListaEnlazadaDistritos()

    
    lista.mostrar_todos()
    lista.buscar_por_id(1)
    lista.eliminar_por_id(1)
    lista.mayor_habitantes()

    
    lista.insertar_final(Distrito(1, "Distrito 1", "Textil", 200, 85))
    lista.mayor_habitantes()

    lista.insertar_final(Distrito(2, "Distrito 2", "Gastronomía", 400, 91))
    lista.insertar_final(Distrito(3, "Distrito 3", "Tecnología", 600, 82))
    lista.insertar_final(Distrito(4, "Distrito 4", "Electrodomésticos", 800, 90))

    
    lista.mostrar_todos()
    lista.buscar_por_id(3)
    lista.buscar_por_id(99)
    lista.mayor_habitantes()

    
    lista.eliminar_por_id(3)
    lista.eliminar_por_id(99)
    lista.mostrar_todos()