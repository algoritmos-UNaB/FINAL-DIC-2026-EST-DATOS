def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Acontecimiento:
    def __init__(self, codigo, sector, descripcion, riesgo):
        self.codigo = validar_entero(codigo, "Código", 1)
        self.sector = validar_texto(sector, "Sector")
        self.descripcion = validar_texto(descripcion, "Descripción")
        self.riesgo = validar_entero(riesgo, "Riesgo", 1)
        if riesgo > 5:
            raise ValueError("Riesgo debe estar entre 1 y 5")

    def __str__(self):
        return (f"Acontecimiento {self.codigo} | Sector: {self.sector} | "
                f"{self.descripcion} | Riesgo: {self.riesgo}")


class Nodo:
    def __init__(self, info, posicion):
        self.info = info
        self.posicion = posicion
        self.sig = None


class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad = validar_entero(capacidad, "Capacidad", 1)
        self.cantidad = 0
        self.frente = None
        self.final = None
        self.indice_frente = 0
        self.indice_insercion = 0

    def cola_vacia(self):
        return self.cantidad == 0

    def cola_llena(self):
        return self.cantidad == self.capacidad

    def registrar(self, acontecimiento):
        if not isinstance(acontecimiento, Acontecimiento):
            raise ValueError("Debe registrar un objeto Acontecimiento")
        if self.cola_llena():
            print(f"Cola llena: no se puede incorporar el acontecimiento {acontecimiento.codigo}")
            return False
        nodo = Nodo(acontecimiento, self.indice_insercion)
        if self.cola_vacia():
            self.frente = nodo
        else:
            self.final.sig = nodo
        self.final = nodo
        self.final.sig = self.frente
        self.indice_insercion = (self.indice_insercion + 1) % self.capacidad
        self.cantidad += 1
        return True

    def procesar(self):
        if self.cola_vacia():
            return None
        acontecimiento = self.frente.info
        if self.cantidad == 1:
            self.frente = None
            self.final = None
        else:
            self.frente = self.frente.sig
            self.final.sig = self.frente
        self.indice_frente = (self.indice_frente + 1) % self.capacidad
        self.cantidad -= 1
        return acontecimiento

    def proximo(self):
        if self.cola_vacia():
            return None
        return self.frente.info

    def mostrar(self):
        if self.cola_vacia():
            print("No hay acontecimientos pendientes")
            return
        actual = self.frente
        for _ in range(self.cantidad):
            print(f"[{actual.posicion}] {actual.info}")
            actual = actual.sig

    def contar_riesgo_alto(self):
        cantidad = 0
        actual = self.frente
        for _ in range(self.cantidad):
            if actual.info.riesgo >= 4:
                cantidad += 1
            actual = actual.sig
        return cantidad


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    cola = ColaCircular(3)
    assert cola.procesar() is None
    assert cola.proximo() is None
    assert cola.contar_riesgo_alto() == 0

    incendio = Acontecimiento(1, "Bosque", "Incendio", 5)
    niebla = Acontecimiento(2, "Selva", "Niebla", 4)
    lluvia = Acontecimiento(3, "Lago", "Lluvia", 1)
    mutos = Acontecimiento(4, "Pradera", "Mutos", 5)

    cola.registrar(incendio)
    assert cola.frente.sig is cola.frente
    cola.registrar(niebla)
    cola.registrar(lluvia)
    assert cola.cola_llena() and cola.indice_insercion == 0
    assert cola.registrar(mutos) is False
    assert cola.contar_riesgo_alto() == 2

    assert cola.procesar() is incendio
    assert cola.registrar(mutos) is True
    assert cola.final.posicion == 0
    assert cola.indice_frente == cola.frente.posicion == 1
    assert cola.final.sig is cola.frente

    for esperado in (niebla, lluvia, mutos):
        assert cola.proximo() is esperado
        assert cola.procesar() is esperado
    assert cola.frente is None and cola.final is None
    assert cola.indice_frente == cola.indice_insercion

    assert debe_fallar(ColaCircular, 0)
    assert debe_fallar(Acontecimiento, 5, "Lago", "Ola", 6)
    assert debe_fallar(Acontecimiento, 5, "Lago", "Ola", 0)


def demostrar():
    cola = ColaCircular(3)
    cola.registrar(Acontecimiento(1, "Bosque", "Incendio forestal", 5))
    cola.registrar(Acontecimiento(2, "Lago", "Lluvia intensa", 2))
    cola.registrar(Acontecimiento(3, "Selva", "Niebla venenosa", 4))
    cola.registrar(Acontecimiento(4, "Pradera", "Ataque de mutos", 5))

    print("\nAcontecimientos pendientes:")
    cola.mostrar()
    print("\nPróximo:", cola.proximo())
    print("Con riesgo 4 o superior:", cola.contar_riesgo_alto())
    print("Procesado:", cola.procesar())
    cola.registrar(Acontecimiento(4, "Pradera", "Ataque de mutos", 5))
    print("\nLa posición 0 se reutiliza:")
    cola.mostrar()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
