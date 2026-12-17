def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Tributo:
    def __init__(self, identificador, nombre, distrito, habilidad, estado="activo"):
        if estado not in ("activo", "eliminado"):
            raise ValueError("Estado debe ser 'activo' o 'eliminado'")
        self.identificador = validar_entero(identificador, "Identificador", 1)
        self.nombre = validar_texto(nombre, "Nombre")
        self.distrito = validar_entero(distrito, "Distrito", 1)
        self.habilidad = validar_entero(habilidad, "Habilidad", 0)
        self.estado = estado

    def __str__(self):
        return (f"{self.identificador} - {self.nombre} | Distrito {self.distrito} | "
                f"Habilidad: {self.habilidad} | Estado: {self.estado}")


class NodoDoble:
    def __init__(self, info):
        self.info = info
        self.ant = None
        self.sig = None


class Alianza:
    def __init__(self):
        self.inicio = None
        self.final = None

    def _buscar_nodo(self, identificador):
        actual = self.inicio
        while actual is not None and actual.info.identificador != identificador:
            actual = actual.sig
        return actual

    def _crear_nodo(self, tributo):
        if not isinstance(tributo, Tributo):
            raise ValueError("El elemento debe ser un objeto Tributo")
        if self._buscar_nodo(tributo.identificador) is not None:
            raise ValueError(f"El tributo {tributo.identificador} ya integra la alianza")
        return NodoDoble(tributo)

    def insertar_al_final(self, tributo):
        nodo = self._crear_nodo(tributo)
        if self.final is None:
            self.inicio = nodo
        else:
            nodo.ant = self.final
            self.final.sig = nodo
        self.final = nodo

    def insertar_al_principio(self, tributo):
        nodo = self._crear_nodo(tributo)
        if self.inicio is None:
            self.final = nodo
        else:
            nodo.sig = self.inicio
            self.inicio.ant = nodo
        self.inicio = nodo

    def eliminar(self, identificador):
        validar_entero(identificador, "Identificador", 1)
        nodo = self._buscar_nodo(identificador)
        if nodo is None:
            return None
        if nodo.ant is None:
            self.inicio = nodo.sig
        else:
            nodo.ant.sig = nodo.sig
        if nodo.sig is None:
            self.final = nodo.ant
        else:
            nodo.sig.ant = nodo.ant
        return nodo.info

    def mostrar_adelante(self):
        if self.inicio is None:
            print("La alianza no tiene integrantes")
            return
        actual = self.inicio
        while actual is not None:
            print(actual.info)
            actual = actual.sig

    def mostrar_atras(self):
        if self.final is None:
            print("La alianza no tiene integrantes")
            return
        actual = self.final
        while actual is not None:
            print(actual.info)
            actual = actual.ant

    def mayor_habilidad(self):
        """Considera a todos los integrantes, activos o eliminados."""
        if self.inicio is None:
            return None
        mayor = self.inicio.info
        actual = self.inicio.sig
        while actual is not None:
            if actual.info.habilidad > mayor.habilidad:
                mayor = actual.info
            actual = actual.sig
        return mayor


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def verificar_enlaces(alianza, esperados):
    anterior = None
    actual = alianza.inicio
    for esperado in esperados:
        assert actual.info is esperado
        assert actual.ant is anterior
        anterior = actual
        actual = actual.sig
    assert actual is None
    assert alianza.final is anterior


def probar():
    alianza = Alianza()
    assert alianza.eliminar(1) is None
    assert alianza.mayor_habilidad() is None

    katniss = Tributo(1, "Katniss", 12, 11)
    peeta = Tributo(2, "Peeta", 12, 8)
    rue = Tributo(3, "Rue", 11, 7, "eliminado")
    finnick = Tributo(4, "Finnick", 4, 10)
    alianza.insertar_al_principio(peeta)
    verificar_enlaces(alianza, (peeta,))
    alianza.insertar_al_final(rue)
    alianza.insertar_al_principio(katniss)
    alianza.insertar_al_final(finnick)
    verificar_enlaces(alianza, (katniss, peeta, rue, finnick))
    assert alianza.mayor_habilidad() is katniss
    assert debe_fallar(alianza.insertar_al_final, katniss)
    assert debe_fallar(Tributo, 5, "Cato", 2, 10, "dormido")
    assert alianza.mostrar_adelante() is None
    assert alianza.mostrar_atras() is None
    assert alianza.eliminar(99) is None
    assert alianza.eliminar(2) is peeta
    verificar_enlaces(alianza, (katniss, rue, finnick))
    assert alianza.eliminar(1) is katniss
    verificar_enlaces(alianza, (rue, finnick))
    assert alianza.eliminar(4) is finnick
    verificar_enlaces(alianza, (rue,))
    assert alianza.eliminar(3) is rue
    verificar_enlaces(alianza, ())


def demostrar():
    alianza = Alianza()
    alianza.insertar_al_final(Tributo(1, "Katniss", 12, 11))
    alianza.insertar_al_final(Tributo(2, "Rue", 11, 7))
    alianza.insertar_al_principio(Tributo(3, "Peeta", 12, 8))

    print("Del primero al último:")
    alianza.mostrar_adelante()
    print("\nDel último al primero:")
    alianza.mostrar_atras()
    print("\nMayor habilidad:", alianza.mayor_habilidad())
    print("Eliminado:", alianza.eliminar(1))
    print("\nIntegrantes restantes:")
    alianza.mostrar_adelante()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
