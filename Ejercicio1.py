 #Ejercicio 1 -- El registro de los distritos

class Distrito:
    
    def __init__(self, numero, nombre, actividad, habitantes, tributos):
        self.numero = numero
        self.nombre = nombre
        self.actividad = actividad
        self.habitantes = habitantes
        self.tributos = tributos

    def __str__(self):
        return (f"Distrito {self.numero}: {self.nombre} | "
                f"Actividad productiva principal: {self.actividad} | "
                f"Cantidad de habitantes: {self.habitantes} | "
                f"Cantidad de tributos que aportó históricamente: {self.tributos}")


class Nodo:
    def __init__(self, distrito):
        self.distrito = distrito
        self.siguiente = None


class ListaDistritos:
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_al_final(self, distrito):
        nuevo = Nodo(distrito)
        if self.esta_vacia():
            self.cabeza = nuevo
            return True

        actual = self.cabeza
        while True:
            if actual.distrito.numero == distrito.numero:
                return False
            if actual.siguiente is None:
                break
            actual = actual.siguiente

        actual.siguiente = nuevo
        return True
    
    def buscar(self, numero):
        actual = self.cabeza
        while actual is not None:
            if actual.distrito.numero == numero:
                return actual.distrito
            actual = actual.siguiente
        return None
    
    def eliminar(self, numero):
        anterior = None
        actual = self.cabeza
        while actual is not None:
            if actual.distrito.numero == numero:
                if anterior is None:          
                    self.cabeza = actual.siguiente
                else:                         
                    anterior.siguiente = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False
    
    def mostrar(self):
        if self.esta_vacia():
            print("No hay distritos registrados.")
            return
        actual = self.cabeza
        while actual is not None:
            print(actual.distrito)
            actual = actual.siguiente

    def mayor_poblacion(self):        
        if self.esta_vacia():
            return None
        mayor = self.cabeza.distrito
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.distrito.habitantes > mayor.habitantes:
                mayor = actual.distrito
            actual = actual.siguiente
        return mayor


if __name__ == "__main__":
    registro = ListaDistritos()
    
    registro.insertar_al_final(Distrito(1, "Distrito 1", "Artículos de lujo y piedras preciosas", 70000, 148))
    registro.insertar_al_final(Distrito(4, "Distrito 3", "pesca y recursos marinos", 95000, 148))
    registro.insertar_al_final(Distrito(11, "Distrito 11", "Agricultura", 120000, 148))
    registro.insertar_al_final(Distrito(12, "Distrito 12", "Minería de carbón", 8000, 150))

    print("--- Distritos registrados ---")
    registro.mostrar()

    print("\n--- Búsqueda del distrito 12 ---")
    print(registro.buscar(12) or "No encontrado")

    print("\n--- Distrito con más habitantes ---")
    print(registro.mayor_poblacion())

    print("\n--- Eliminación del distrito 4 ---")
    print("Eliminado" if registro.eliminar(4) else "No encontrado")
    registro.mostrar()
