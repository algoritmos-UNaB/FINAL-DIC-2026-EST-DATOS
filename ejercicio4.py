
class Solicitud:
    def __init__(self, numero, tributo, tipo_suministro, cantidad, estado):
        if (
            numero is None
            or str(tributo).strip() == ""
            or str(tipo_suministro).strip() == ""
            or str(estado).strip() == ""
        ):
            raise ValueError(
                "Numero, tributo, tipo de suministro y estado son obligatorios."
            )
        if cantidad < 0:
            raise ValueError("La cantidad solicitada no puede ser negativa.")

        self.numero = numero
        self.tributo = tributo
        self.tipo_suministro = tipo_suministro
        self.cantidad = cantidad
        self.estado = estado

    def __str__(self):
        return (
            f"Solicitud #{self.numero} | Tributo: {self.tributo} | "
            f"Suministro: {self.tipo_suministro} | Cantidad: {self.cantidad} | "
            f"Estado: {self.estado}"
        )


class NodoSolicitud:
    def __init__(self, solicitud):
        self.solicitud = solicitud
        self.siguiente = None


class ColaSuministros:
    def __init__(self):
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.frente is None

    # a. Encolar una nueva solicitud
    def encolar(self, solicitud):
        if not isinstance(solicitud, Solicitud):
            raise TypeError("Debe ingresar un objeto Solicitud.")

        nuevo = NodoSolicitud(solicitud)
        if self.esta_vacia():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    # b. Atender la solicitud mas antigua, quitandola de la cola
    def atender_solicitud(self):
        if self.esta_vacia():
            print("No hay solicitudes pendientes en la cola.")
            return None

        atendida = self.frente.solicitud
        atendida.estado = "Atendida"
        self.frente = self.frente.siguiente

        # Si se quito el ultimo elemento, final tambien debe quedar en None
        if self.frente is None:
            self.final = None

        print(f"Solicitud atendida: {atendida}")
        return atendida

    # c. Consultar la proxima solicitud que sera atendida sin eliminarla
    def consultar_proxima(self):
        if self.esta_vacia():
            print("No hay proximas solicitudes para atender.")
            return None

        print(f"Proxima solicitud: {self.frente.solicitud}")
        return self.frente.solicitud

    # d. Mostrar todas las solicitudes pendientes
    def mostrar_pendientes(self):
        if self.esta_vacia():
            print("No hay solicitudes pendientes.")
            return

        print("Solicitudes pendientes (del frente al final):")
        actual = self.frente
        while actual is not None:
            print("  -", actual.solicitud)
            actual = actual.siguiente

    # e. Contar cuantas solicitudes corresponden a un tributo determinado
    def contar_por_tributo(self, tributo):
        contador = 0
        actual = self.frente
        while actual is not None:
            if actual.solicitud.tributo == tributo:
                contador += 1
            actual = actual.siguiente

        print(f"Solicitudes del tributo '{tributo}': {contador}")
        return contador


if __name__ == "__main__":
    cola = ColaSuministros()

    
    cola.mostrar_pendientes()
    cola.consultar_proxima()
    cola.atender_solicitud()
    cola.contar_por_tributo("Ariana")

    
    cola.encolar(Solicitud(1, "Ariana", "Agua", 10, "Pendiente"))
    cola.encolar(Solicitud(2, "Evelyn", "Vendas", 5, "Pendiente"))
    cola.encolar(Solicitud(3, "Ariana", "Cuerda", 3, "Pendiente"))
    cola.encolar(Solicitud(4, "Nicole", "Antorchas", 6, "Pendiente"))

    print("\n--- Estado inicial de la cola ---")
    cola.consultar_proxima()
    cola.mostrar_pendientes()
    cola.contar_por_tributo("Ariana")
    cola.contar_por_tributo("Dylan")

    
    print("\n--- Atendiendo solicitudes ---")
    cola.atender_solicitud()
    cola.atender_solicitud()
    cola.mostrar_pendientes()

    cola.atender_solicitud()
    cola.atender_solicitud()
    cola.mostrar_pendientes()
    cola.atender_solicitud()