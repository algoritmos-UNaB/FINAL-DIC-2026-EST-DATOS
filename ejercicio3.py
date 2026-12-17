
class Prueba:
    def __init__(self, codigo, descripcion, dificultad, puntaje_maximo):
        if codigo is None or str(descripcion).strip() == "":
            raise ValueError("El código y la descripción de la prueba son obligatorios.")
        if dificultad < 0 or puntaje_maximo < 0:
            raise ValueError(
                "El nivel de dificultad y el puntaje máximo no pueden ser negativos."
            )

        self.codigo = codigo
        self.descripcion = descripcion
        self.dificultad = dificultad
        self.puntaje_maximo = puntaje_maximo

    def __str__(self):
        return (
            f"Código: {self.codigo} | Descripción: {self.descripcion} | "
            f"Dificultad: {self.dificultad} | Puntaje máximo: {self.puntaje_maximo}"
        )


class NodoPrueba:
    def __init__(self, prueba):
        self.prueba = prueba
        self.siguiente = None


class PilaPruebas:
    def __init__(self):
        self.tope = None

    def esta_vacia(self):
        return self.tope is None

    # a. Apilar una nueva prueba
    def apilar(self, prueba):
        if not isinstance(prueba, Prueba):
            raise TypeError("Debe ingresar un objeto Prueba.")

        nuevo = NodoPrueba(prueba)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    # b. Desapilar la prueba que corresponde realizar a continuación e informar sus datos
    def desapilar(self):
        if self.esta_vacia():
            print("No hay pruebas pendientes en la pila.")
            return None

        prueba_actual = self.tope.prueba
        self.tope = self.tope.siguiente
        print(f"Prueba desapilada a realizar: {prueba_actual}")
        return prueba_actual

    # c. Consultar cuál es la próxima prueba sin quitarla de la pila
    def consultar_proxima(self):
        if self.esta_vacia():
            print("No hay próximas pruebas pendientes.")
            return None

        proxima = self.tope.prueba
        print(f"Próxima prueba: {proxima}")
        return proxima

    # d. Mostrar todas las pruebas pendientes sin perder la información
    # ni alterar el orden original de la pila
    def mostrar_pendientes(self):
        if self.esta_vacia():
            print("No hay pruebas pendientes.")
            return

        auxiliar = PilaPruebas()
        print("Pruebas pendientes (del tope a la base):")

        while not self.esta_vacia():
            prueba = self.tope.prueba
            self.tope = self.tope.siguiente
            print("  -", prueba)
            auxiliar.apilar(prueba)

        # Restaurar la pila original
        while not auxiliar.esta_vacia():
            prueba = auxiliar.tope.prueba
            auxiliar.tope = auxiliar.tope.siguiente
            self.apilar(prueba)

    # e. Contar cuántas pruebas tienen un nivel de dificultad superior a un valor dado

    def contar_dificultad_superior_a(self, limite_dificultad):
        auxiliar = PilaPruebas()
        contador = 0

        while not self.esta_vacia():
            prueba = self.tope.prueba
            self.tope = self.tope.siguiente
            if prueba.dificultad > limite_dificultad:
                contador += 1
            auxiliar.apilar(prueba)

        # Restaurar la pila original
        while not auxiliar.esta_vacia():
            prueba = auxiliar.tope.prueba
            auxiliar.tope = auxiliar.tope.siguiente
            self.apilar(prueba)

        print(
            f"Pruebas con dificultad superior a {limite_dificultad}: {contador}"
        )
        return contador


if __name__ == "__main__":
    pila = PilaPruebas()

    
    pila.mostrar_pendientes()
    pila.consultar_proxima()
    pila.desapilar()
    pila.contar_dificultad_superior_a(5)

    
    pila.apilar(Prueba(101, "Tiro con arco", 4, 50))
    pila.apilar(Prueba(102, "Escalada en roca", 7, 80))
    pila.apilar(Prueba(103, "Camuflaje en bosque", 6, 70))
    pila.apilar(Prueba(104, "Combate cuerpo a cuerpo", 9, 100))

    
    print("\n--- Estado actual de la pila ---")
    pila.consultar_proxima()
    pila.mostrar_pendientes()
    pila.contar_dificultad_superior_a(6)

    
    print("\n--- Realizar prueba del tope ---")
    pila.desapilar()
    pila.consultar_proxima()
    pila.mostrar_pendientes()