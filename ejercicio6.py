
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
            