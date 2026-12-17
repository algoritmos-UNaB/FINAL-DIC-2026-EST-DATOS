# Ejercicio 3 -- El entrenamiento de los tributos


class Prueba:
    def __init__(self, codigo, descripcion, dificultad, puntaje_maximo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.dificultad = dificultad
        self.puntaje_maximo = puntaje_maximo

    def __str__(self):
        return (f"[{self.codigo}] {self.descripcion} | "
                f"Dificultad: {self.dificultad} | "
                f"Puntaje máximo: {self.puntaje_maximo}")


class Nodo:
    def __init__(self, prueba):
        self.prueba = prueba
        self.siguiente = None


class PilaPruebas:
    def __init__(self):
        self.tope = None

    def esta_vacia(self):
        return self.tope is None
    
    def apilar(self, prueba):
        nuevo = Nodo(prueba)
        nuevo.siguiente = self.tope
        self.tope = nuevo
    
    def desapilar(self):
        """Quita y devuelve la prueba del tope, o None si está vacía."""
        if self.esta_vacia():
            return None
        prueba = self.tope.prueba
        self.tope = self.tope.siguiente
        return prueba
    
    def ver_tope(self):
        if self.esta_vacia():
            return None
        return self.tope.prueba

    def mostrar(self):
        if self.esta_vacia():
            print("No hay pruebas pendientes.")
            return

        auxiliar = PilaPruebas()
        while not self.esta_vacia():
            prueba = self.desapilar()
            print(prueba)
            auxiliar.apilar(prueba)

        # Restaurar el orden original
        while not auxiliar.esta_vacia():
            self.apilar(auxiliar.desapilar())

    def contar_dificultad_mayor(self, valor):
        auxiliar = PilaPruebas()
        cantidad = 0
        while not self.esta_vacia():
            prueba = self.desapilar()
            if prueba.dificultad > valor:
                cantidad += 1
            auxiliar.apilar(prueba)

        # Restaurar el orden original
        while not auxiliar.esta_vacia():
            self.apilar(auxiliar.desapilar())
        return cantidad


if __name__ == "__main__":
    pruebas = PilaPruebas()

    pruebas.apilar(Prueba("P01", "Camuflaje", 3, 50))
    pruebas.apilar(Prueba("P02", "Tiro con arco", 8, 100))
    pruebas.apilar(Prueba("P03", "Encender fuego", 5, 70))
    pruebas.apilar(Prueba("P04", "Combate cuerpo a cuerpo", 9, 100))

    print("--- Pruebas pendientes ---")
    pruebas.mostrar()

    print("\n--- Próxima prueba ---")
    print(pruebas.ver_tope())

    print("\n--- Con dificultad mayor a 5 ---")
    print(pruebas.contar_dificultad_mayor(5))

    print("\n--- Se realiza una prueba ---")
    print(pruebas.desapilar())

    print("\n--- Pendientes ---")
    pruebas.mostrar()