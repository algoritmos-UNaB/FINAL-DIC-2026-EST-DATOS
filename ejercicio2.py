def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Participante:
    def __init__(self, nombre, edad, distrito, inscripciones):
        self.nombre = validar_texto(nombre, "Nombre")
        self.edad = validar_entero(edad, "Edad", 1)
        self.distrito = validar_entero(distrito, "Distrito", 1)
        self.inscripciones = validar_entero(inscripciones, "Inscripciones", 1)

    def va_antes_que(self, otro):
        if self.distrito != otro.distrito:
            return self.distrito < otro.distrito
        return self.edad < otro.edad

    def __str__(self):
        return (f"Distrito {self.distrito} | {self.nombre} | {self.edad} años | "
                f"Inscripciones: {self.inscripciones}")


class Nodo:
    def __init__(self, info):
        self.info = info
        self.sig = None


class ListaParticipantes:
    def __init__(self):
        self.inicio = None

    def registrar(self, participante):
        if not isinstance(participante, Participante):
            raise ValueError("Debe registrar un objeto Participante")
        if self.buscar(participante.nombre, participante.distrito) is not None:
            raise ValueError(f"{participante.nombre} ya está registrado en ese distrito")
        nodo = Nodo(participante)
        anterior = None
        actual = self.inicio
        while actual is not None and not participante.va_antes_que(actual.info):
            anterior = actual
            actual = actual.sig
        nodo.sig = actual
        if anterior is None:
            self.inicio = nodo
        else:
            anterior.sig = nodo

    def mostrar_distrito(self, distrito):
        """Muestra los participantes del distrito y devuelve cuántos son."""
        validar_entero(distrito, "Distrito", 1)
        cantidad = 0
        actual = self.inicio
        while actual is not None and actual.info.distrito <= distrito:
            if actual.info.distrito == distrito:
                print(actual.info)
                cantidad += 1
            actual = actual.sig
        if cantidad == 0:
            print(f"No hay participantes del distrito {distrito}")
        return cantidad

    def buscar(self, nombre, distrito):
        actual = self.inicio
        while actual is not None:
            if actual.info.nombre == nombre and actual.info.distrito == distrito:
                return actual.info
            actual = actual.sig
        return None

    def eliminar(self, nombre, distrito):
        anterior = None
        actual = self.inicio
        while actual is not None and not (
            actual.info.nombre == nombre and actual.info.distrito == distrito
        ):
            anterior = actual
            actual = actual.sig
        if actual is None:
            return None
        if anterior is None:
            self.inicio = actual.sig
        else:
            anterior.sig = actual.sig
        return actual.info

    def contar_con_varias_inscripciones(self):
        cantidad = 0
        actual = self.inicio
        while actual is not None:
            if actual.info.inscripciones > 1:
                cantidad += 1
            actual = actual.sig
        return cantidad

    def mostrar(self):
        if self.inicio is None:
            print("No hay participantes registrados")
        actual = self.inicio
        while actual is not None:
            print(actual.info)
            actual = actual.sig


def debe_fallar(funcion, *argumentos):
    try:
        funcion(*argumentos)
    except ValueError:
        return True
    return False


def probar():
    lista = ListaParticipantes()
    assert lista.buscar("Katniss", 12) is None
    assert lista.eliminar("Katniss", 12) is None
    assert lista.contar_con_varias_inscripciones() == 0

    medio = Participante("Finnick", 14, 4, 1)
    final = Participante("Katniss", 16, 12, 20)
    principio = Participante("Glimmer", 17, 1, 1)
    menor_mismo_distrito = Participante("Prim", 12, 12, 1)
    for participante in (medio, final, principio, menor_mismo_distrito):
        lista.registrar(participante)

    actual = lista.inicio
    for esperado in (principio, medio, menor_mismo_distrito, final):
        assert actual.info is esperado
        actual = actual.sig
    assert actual is None

    assert lista.buscar("Katniss", 12) is final
    assert lista.buscar("Katniss", 4) is None
    assert lista.contar_con_varias_inscripciones() == 1
    assert debe_fallar(lista.registrar, Participante("Katniss", 18, 12, 2))
    assert debe_fallar(Participante, "Rue", 12, 11, 0)

    assert lista.eliminar("Glimmer", 1) is principio
    assert lista.inicio.info is medio
    assert lista.eliminar("Prim", 12) is menor_mismo_distrito
    assert lista.inicio.sig.info is final
    assert lista.eliminar("Katniss", 12) is final
    assert lista.eliminar("Finnick", 4) is medio
    assert lista.inicio is None


def demostrar():
    lista = ListaParticipantes()
    lista.registrar(Participante("Peeta", 16, 12, 5))
    lista.registrar(Participante("Rue", 12, 11, 1))
    lista.registrar(Participante("Prim", 12, 12, 1))
    lista.registrar(Participante("Marvel", 17, 1, 3))
    lista.registrar(Participante("Gale", 18, 12, 42))

    print("Participantes ordenados por distrito y edad:")
    lista.mostrar()
    print("\nParticipantes del distrito 12:")
    lista.mostrar_distrito(12)
    print("\nParticipantes del distrito 5:")
    lista.mostrar_distrito(5)
    print("\nBúsqueda de Rue (11):", lista.buscar("Rue", 11))
    print("Con más de una inscripción:", lista.contar_con_varias_inscripciones())
    print("Eliminado:", lista.eliminar("Prim", 12))
    print("\nLista final:")
    lista.mostrar()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()
