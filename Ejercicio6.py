# Ejercicio 6 -- El control de acontecimientos **Estructura: Cola circular**


class Acontecimiento:
    def __init__(self, codigo, sector, descripcion, riesgo):
        if not 1 <= riesgo <= 5:
            raise ValueError("El nivel de riesgo debe estar entre 1 y 5.")
        self.codigo = codigo
        self.sector = sector
        self.descripcion = descripcion
        self.riesgo = riesgo

    def __str__(self):
        return (f"[{self.codigo}] {self.sector}: {self.descripcion} "
                f"(riesgo {self.riesgo})")


class Nodo:
    def __init__(self, acontecimiento):
        self.acontecimiento = acontecimiento
        self.siguiente = None


class ColaCircularEnlazada:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cantidad = 0
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.cantidad == 0

    def esta_llena(self):
        return self.cantidad == self.capacidad
    
    def encolar(self, acontecimiento):
        if self.esta_llena():
            print(f"Cola llena: no se puede incorporar {acontecimiento.codigo}.")
            return False
        nuevo = Nodo(acontecimiento)
        if self.esta_vacia():
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo
        self.final.siguiente = self.frente     # cierra el círculo
        self.cantidad += 1
        return True
    
    def desencolar(self):
        if self.esta_vacia():
            return None
        acontecimiento = self.frente.acontecimiento
        if self.cantidad == 1:
            self.frente = self.final = None
        else:
            self.frente = self.frente.siguiente
            self.final.siguiente = self.frente
        self.cantidad -= 1
        return acontecimiento
    
    def ver_frente(self):
        return None if self.esta_vacia() else self.frente.acontecimiento

    def mostrar(self):
        if self.esta_vacia():
            print("No hay acontecimientos pendientes.")
        actual = self.frente
        for _ in range(self.cantidad):
            print(actual.acontecimiento)
            actual = actual.siguiente
    
    def contar_riesgo_alto(self):
        total = 0
        actual = self.frente
        for _ in range(self.cantidad):
            if actual.acontecimiento.riesgo >= 4:
                total += 1
            actual = actual.siguiente
        return total


def probar(cola):
    cola.encolar(Acontecimiento("A1", "Norte", "Incendio", 5))
    cola.encolar(Acontecimiento("A2", "Lago", "Inundación", 3))
    cola.encolar(Acontecimiento("A3", "Bosque", "Rastrevíspulas", 4))
    cola.encolar(Acontecimiento("A4", "Cornucopia", "Mutos", 5))   # llena

    print("Procesado:", cola.desencolar())
    cola.encolar(Acontecimiento("A4", "Cornucopia", "Mutos", 5))   # da la vuelta

    print("Próximo:", cola.ver_frente())
    cola.mostrar()
    print("Riesgo >= 4:", cola.contar_riesgo_alto())

    while not cola.esta_vacia():
        cola.desencolar()
    cola.mostrar()


if __name__ == "__main__":
    probar(ColaCircularEnlazada(3))