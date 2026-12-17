def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Solicitud:
    def __init__(self, numero, tributo, suministro, cantidad):
        self.numero = validar_entero(numero, "Número", 1)
        self.tributo = validar_texto(tributo, "Tributo")
        self.suministro = validar_texto(suministro, "Suministro")
        self.cantidad = validar_entero(cantidad, "Cantidad", 1)
        self.estado = "pendiente"

    def __str__(self):
        return (f"Solicitud {self.numero} | {self.tributo} | {self.suministro} x "
                f"{self.cantidad} | Estado: {self.estado}")


class Nodo:
    def __init__(self, info):
        self.info = info
        self.sig = None


class ColaSolicitudes:
    def __init__(self):
        self.frente = None
        self.final = None

    def cola_vacia(self):
        return self.frente is None

    def encolar(self, solicitud):
        if not isinstance(solicitud, Solicitud):
            raise ValueError("El elemento debe ser un objeto de solicitud")
        nodo = Nodo(solicitud)
        if self.cola_vacia():
            self.frente = nodo
        else:
            self.final.sig = nodo
        self.final = nodo

    def atender(self):
        if self.cola_vacia():
            return None
        solicitud = self.frente.info
        self.frente = self.frente.sig
        if self.frente is None:
            self.final = None
        solicitud.estado = "atendida"
        return solicitud

    def proxima(self):
        if self.cola_vacia():
            return None
        return self.frente.info

    def mostrar(self):
        if self.cola_vacia():
            print("No hay solicitudes pendientes")
            return
        actual = self.frente
        while actual is not None:
            print(actual.info)
            actual = actual.sig

    def contar_por_tributo(self, tributo):
        tributo = validar_texto(tributo, "Tributo")
        cantidad = 0
        actual = self.frente
        while actual is not None:
            if actual.info.tributo == tributo:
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
    cola = ColaSolicitudes()
    assert cola.atender() is None
    assert cola.proxima() is None
    assert cola.contar_por_tributo("Katniss") == 0

    agua = Solicitud(1, "Katniss", "Agua", 2)
    pan = Solicitud(2, "Rue", "Pan", 1)
    medicina = Solicitud(3, "Katniss", "Medicina", 1)
    for solicitud in (agua, pan, medicina):
        cola.encolar(solicitud)
    assert cola.proxima() is agua
    assert agua.estado == "pendiente"
    assert cola.contar_por_tributo("Katniss") == 2
    assert cola.contar_por_tributo("Peeta") == 0

    for esperada in (agua, pan, medicina):
        assert cola.atender() is esperada
        assert esperada.estado == "atendida"
    assert cola.frente is None and cola.final is None

    cuerda = Solicitud(4, "Peeta", "Cuerda", 1)
    cola.encolar(cuerda)
    assert cola.frente is cola.final and cola.proxima() is cuerda
    assert debe_fallar(Solicitud, 5, "Peeta", "Pan", 0)


def demostrar():
    cola = ColaSolicitudes()
    cola.encolar(Solicitud(101, "Katniss", "Medicina", 1))
    cola.encolar(Solicitud(102, "Peeta", "Agua", 3))
    cola.encolar(Solicitud(103, "Katniss", "Flechas", 12))

    print("Solicitudes pendientes:")
    cola.mostrar()
    print("\nPróxima:", cola.proxima())
    print("Solicitudes de Katniss:", cola.contar_por_tributo("Katniss"))
    print("Atendida:", cola.atender())
    print("\nSolicitudes restantes:")
    cola.mostrar()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
