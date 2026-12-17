# Ejercicio 4 -- El depósito de suministros

class Solicitud:
    def __init__(self, numero, tributo, suministro, cantidad, estado="Pendiente"):
        self.numero = numero
        self.tributo = tributo
        self.suministro = suministro
        self.cantidad = cantidad
        self.estado = estado

    def __str__(self):
        return (f"Solicitud {self.numero} | Tributo: {self.tributo} | "
                f"Suministro: {self.suministro} | "
                f"Cantidad: {self.cantidad} | Estado: {self.estado}")


class Nodo:
    def __init__(self, solicitud):
        self.solicitud = solicitud
        self.siguiente = None


class ColaSolicitudes:
    def __init__(self):
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.frente is None
    
    def encolar(self, solicitud):
        nuevo = Nodo(solicitud)
        if self.esta_vacia():
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo
    
    def atender(self):
        """Quita y devuelve la solicitud del frente, o None si está vacía."""
        if self.esta_vacia():
            return None
        solicitud = self.frente.solicitud
        self.frente = self.frente.siguiente
        if self.frente is None:     
            self.final = None
        solicitud.estado = "Atendida"
        return solicitud
    
    def ver_frente(self):
        if self.esta_vacia():
            return None
        return self.frente.solicitud
    
    def mostrar(self):
        if self.esta_vacia():
            print("No hay solicitudes pendientes.")
            return
        actual = self.frente
        while actual is not None:
            print(actual.solicitud)
            actual = actual.siguiente

    def contar_por_tributo(self, tributo):
        cantidad = 0
        actual = self.frente
        while actual is not None:
            if actual.solicitud.tributo.lower() == tributo.lower():
                cantidad += 1
            actual = actual.siguiente
        return cantidad


if __name__ == "__main__":
    cola = ColaSolicitudes()

    cola.encolar(Solicitud(1, "Martin Sanchez", "Cerveza", 1))
    cola.encolar(Solicitud(2, "Micaela Ortiz", "Pancito", 3))
    cola.encolar(Solicitud(3, "Fausto Keb", "Un Asado", 2))

    print("--- Solicitudes pendientes ---")
    cola.mostrar()

    print("\n--- Próxima solicitud ---")
    print(cola.ver_frente())

    print("\n--- Solicitudes de Martin Sanchez ---")
    print(cola.contar_por_tributo("Martin Sanchez"))

    print("\n--- Atención de todas las solicitudes ---")
    while not cola.esta_vacia():
        print(cola.atender())

    print("\n--- Cola vacía ---")
    cola.mostrar()

    print("\n--- Se encola después de vaciar ---")
    cola.encolar(Solicitud(4, "Mi Perro", "Vendas", 1))
    cola.mostrar()