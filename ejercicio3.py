def validar_entero(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{campo} debe ser un entero mayor o igual a {minimo}")
    return valor


def validar_texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


class Prueba:
    def __init__(self, codigo, descripcion, dificultad, puntaje_maximo):
        self.codigo = validar_entero(codigo, "Código", 1)
        self.descripcion = validar_texto(descripcion, "Descripción")
        self.dificultad = validar_entero(dificultad, "Dificultad", 1)
        self.puntaje_maximo = validar_entero(puntaje_maximo, "Puntaje máximo", 1)

    def __str__(self):
        return (f"Prueba {self.codigo} | {self.descripcion} | "
                f"Dificultad: {self.dificultad} | Puntaje máximo: {self.puntaje_maximo}")


class Nodo:
    def __init__(self, info):
        self.info = info
        self.sig = None


class PilaPruebas:
    def __init__(self):
        self.cima = None

    def pila_vacia(self):
        return self.cima is None

    def apilar(self, prueba):
        if not isinstance(prueba, Prueba):
            raise ValueError("El elemento debe ser un objeto de prueba")
        nodo = Nodo(prueba)
        nodo.sig = self.cima
        self.cima = nodo

    def desapilar(self):
        if self.pila_vacia():
            return None
        prueba = self.cima.info
        self.cima = self.cima.sig
        return prueba

    def proxima(self):
        if self.pila_vacia():
            return None
        return self.cima.info

    def mostrar(self):
        if self.pila_vacia():
            print("No hay pruebas pendientes")
            return
        actual = self.cima
        while actual is not None:
            print(actual.info)
            actual = actual.sig

    def contar_dificultad_superior(self, dificultad):
        cantidad = 0
        actual = self.cima
        while actual is not None:
            if actual.info.dificultad > dificultad:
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
    pila = PilaPruebas()
    assert pila.desapilar() is None
    assert pila.proxima() is None
    assert pila.contar_dificultad_superior(0) == 0

    arco = Prueba(1, "Tiro con arco", 5, 10)
    nudos = Prueba(2, "Nudos", 2, 5)
    camuflaje = Prueba(3, "Camuflaje", 7, 8)
    for prueba in (arco, nudos, camuflaje):
        pila.apilar(prueba)
    assert pila.proxima() is camuflaje
    assert pila.contar_dificultad_superior(2) == 2
    assert pila.contar_dificultad_superior(7) == 0

    for esperada in (camuflaje, nudos, arco):
        assert pila.desapilar() is esperada
    assert pila.pila_vacia()
    pila.mostrar()
    assert debe_fallar(Prueba, 4, "", 1, 1)
    assert debe_fallar(Prueba, 4, "Lanza", "alta", 1)


def demostrar():
    pila = PilaPruebas()
    pila.apilar(Prueba(1, "Tiro con arco", 8, 12))
    pila.apilar(Prueba(2, "Reconocimiento de plantas", 3, 6))
    pila.apilar(Prueba(3, "Combate con lanza", 9, 12))

    print("Pruebas pendientes:")
    pila.mostrar()
    print("\nPróxima:", pila.proxima())
    print("Con dificultad superior a 5:", pila.contar_dificultad_superior(5))
    print("Realizada:", pila.desapilar())
    print("\nPruebas restantes:")
    pila.mostrar()


if __name__ == "__main__":
    probar()
    print("Pruebas correctas\n")
    demostrar()