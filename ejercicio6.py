
class Acontecimiento:
    def __init__(self, codigo, sector, descripcion, riesgo):
        if codigo is None or str(sector).strip() == "" or str(descripcion).strip() == "":
            raise ValueError("Codigo, sector y descripcion son obligatorios.")
        if not (1 <= riesgo <= 5):
            raise ValueError("El nivel de riesgo debe estar entre 1 y 5.")

        self.codigo = codigo
        self.sector = sector
        self.descripcion = descripcion
        self.riesgo = riesgo

    def __str__(self):
        return (
            f"Codigo: {self.codigo} | Sector: {self.sector} | "
            f"Descripcion: {self.descripcion} | Riesgo: {self.riesgo}"
        )


class NodoCircular:
    def __init__(self, indice, acontecimiento=None):
        self.indice = indice
        self.acontecimiento = acontecimiento
        self.siguiente = None


class ColaCircularAcontecimientos:
    def __init__(self, capacidad):
        if capacidad <= 0:
            raise ValueError("La capacidad de la cola circular debe ser mayor a 0.")

        self.capacidad = capacidad
        self.cantidad = 0
        self.frente = 0
        self.posicion_insercion = 0

        # Construccion de la lista enlazada circular de tamano fijo
        primer_nodo = NodoCircular(0)
        actual = primer_nodo
        for i in range(1, capacidad):
            nuevo = NodoCircular(i)
            actual.siguiente = nuevo
            actual = nuevo
        actual.siguiente = primer_nodo

        self.inicio_anillo = primer_nodo
        self.nodo_frente = primer_nodo
        self.nodo_insercion = primer_nodo

    def esta_vacia(self):
        return self.cantidad == 0

    def esta_llena(self):
        return self.cantidad == self.capacidad

    def _obtener_nodo(self, indice):
        actual = self.inicio_anillo
        for _ in range(indice):
            actual = actual.siguiente
        return actual

    def _sincronizar_enlaces(self):
        self.nodo_frente = self._obtener_nodo(self.frente)
        self.nodo_insercion = self._obtener_nodo(self.posicion_insercion)
        if self.cantidad > 0:
            ultimo_idx = (self.posicion_insercion - 1) % self.capacidad
            nodo_ultimo = self._obtener_nodo(ultimo_idx)
            nodo_ultimo.siguiente = self.nodo_frente

# a. Registrar un nuevo acontecimiento. Si la cola esta llena, informar que no es posible incorporarlo.
    def registrar_acontecimiento(self, acontecimiento):
        if not isinstance(acontecimiento, Acontecimiento):
            raise TypeError("Debe ingresar un objeto Acontecimiento.")

        if self.esta_llena():
            print("La cola circular esta llena. No es posible incorporar el acontecimiento.")
            return False

        nodo_destino = self._obtener_nodo(self.posicion_insercion)
        nodo_destino.acontecimiento = acontecimiento
        self.posicion_insercion = (self.posicion_insercion + 1) % self.capacidad
        self.cantidad += 1
        self._sincronizar_enlaces()

        print(f"Acontecimiento registrado: {acontecimiento}")
        return True

    # b. Procesar el acontecimiento mas antiguo.
    def procesar_mas_antiguo(self):
        if self.esta_vacia():
            print("No hay acontecimientos pendientes para procesar.")
            return None

        nodo_actual = self._obtener_nodo(self.frente)
        procesado = nodo_actual.acontecimiento
        nodo_actual.acontecimiento = None

        self.frente = (self.frente + 1) % self.capacidad
        self.cantidad -= 1
        self._sincronizar_enlaces()

        print(f"Acontecimiento procesado: {procesado}")
        return procesado

    # c. Consultar el proximo acontecimiento sin quitarlo.
    def consultar_proximo(self):
        if self.esta_vacia():
            print("No hay proximos acontecimientos.")
            return None

        proximo = self._obtener_nodo(self.frente).acontecimiento
        print(f"Proximo acontecimiento: {proximo}")
        return proximo

    # d. Mostrar todos los acontecimientos pendientes respetando su orden de llegada.
    def mostrar_pendientes(self):
        if self.esta_vacia():
            print("No hay acontecimientos pendientes.")
            return

        print("Acontecimientos pendientes (orden de llegada):")
        indice = self.frente
        for _ in range(self.cantidad):
            nodo = self._obtener_nodo(indice)
            print("  -", nodo.acontecimiento)
            indice = (indice + 1) % self.capacidad

    # e. Informar cuantos acontecimientos tienen nivel de riesgo igual o superior a 4.
    def contar_riesgo_alto(self):
        contador = 0
        indice = self.frente
        for _ in range(self.cantidad):
            nodo = self._obtener_nodo(indice)
            if nodo.acontecimiento.riesgo >= 4:
                contador += 1
            indice = (indice + 1) % self.capacidad

        print(f"Acontecimientos con riesgo >= 4: {contador}")
        return contador


if __name__ == "__main__":
    cola = ColaCircularAcontecimientos(capacidad=4)

    # Cola vacia
    cola.mostrar_pendientes()
    cola.consultar_proximo()
    cola.procesar_mas_antiguo()
    cola.contar_riesgo_alto()

    
    print("\n--- Registro de acontecimientos ---")
    cola.registrar_acontecimiento(Acontecimiento(1, "Sector Norte", "Tormenta electrica", 4))
    cola.registrar_acontecimiento(Acontecimiento(2, "Sur", "Control de rutina", 2))
    cola.registrar_acontecimiento(Acontecimiento(3, "Bosque Este", "Rastreo de tributos", 2))
    cola.registrar_acontecimiento(Acontecimiento(4, "Zona de pantano", "Niebla densa", 3))
    cola.registrar_acontecimiento(Acontecimiento(5, "Sector Sur", "Fuego controlado", 4))

    print("\n--- Estado y conteo ---")
    cola.consultar_proximo()
    cola.mostrar_pendientes()
    cola.contar_riesgo_alto()

    
    print("\n--- Procesar y reutilizar posiciones con modulo ---")
    cola.procesar_mas_antiguo()
    cola.procesar_mas_antiguo()
    cola.registrar_acontecimiento(Acontecimiento(6, "Sector Oeste", "Enjambre de bichos", 5))
    cola.mostrar_pendientes()
    cola.contar_riesgo_alto()
