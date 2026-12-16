# Ejercicio 2 -- La cosecha

# **Estructura: Lista simplemente enlazada ordenada**

# Durante la ceremonia de la cosecha se registran los posibles tributos de
# cada distrito. De cada participante se conoce:

# -   Nombre.
# -   Edad.
# -   Distrito.
# -   Cantidad de veces que su nombre fue ingresado en la cosecha.

# Implementar una lista simplemente enlazada que mantenga a los
# participantes ordenados por distrito y, dentro de cada distrito, por
# edad ascendente.

# Desarrollar las siguientes operaciones:

# a.  Registrar un nuevo participante respetando el orden establecido.\
# b.  Buscar e informar todos los participantes de un distrito
#     determinado.\
# c.  Buscar un participante por nombre y distrito.\
# d.  Eliminar de la lista a un participante identificado por nombre y
#     distrito.\
# e.  Informar cuántos participantes tienen más de una inscripción en la
#     cosecha.

# **Consideraciones:** resolver la inserción ordenada mediante el
# recorrido y manipulación de enlaces. Contemplar inserciones al
# principio, en el medio y al final.

class Nodo:
    def __init__(self, dato):
        self.siguiente = None
    
class Participante:
    def __init__(self, nombre, edad: int, distrito: int, inscripciones: int):
        self.nombre = nombre
        self.edad = edad
        self.distrito = distrito
        self.inscripciones = inscripciones
    
    def va_antes(self, p1, p2):
        if p1.distrito != p2.distrito:
            return p1.distrito < p2.distrito
        return p1.edad < p2.edad

    def registrar_participante(self):
        nombre = input("Ingrese nombre: ")
        edad = int(input("Edad: "))
        distrito = int(input("Distrito: "))
        inscripciones = int(input("Cantidad de inscripciones: "))
        participante = Participante(nombre, edad, distrito, inscripciones)
        nuevo = Nodo(participante)
        if self.head is None or self.va_antes(participante, self.head.dato):
            nuevo.siguiente = self.head
            self.head = nuevo
        else:
            actual = self.head
            while actual.siguiente is not None and self.va_antes(actual.siguiente.dato, participante):
                actual = actual.siguiente
            nuevo.siguiente = actual.siguiente
            actual.siguiente = nuevo
    
    def buscar_por_distrito(self):
        while self.head is not None:
            distrito = int(input("Ingrese distrito a buscar: "))
            actual = self.head
            while actual:
                if actual.dato.distrito == distrito:
                    return actual.dato
            return "No se encontro participantes de ese distrito. "
        return "No hay participantes en la lista. "
        
    def buscar_participante(self):
        while self.head is not None:
            nombre = input("Ingrese nombre:").strip().lower()
            distrito = int(input("Ingrese distrito: "))
            actual = self.head
            while actual:
                if actual.dato.nombre.strip().lower() == nombre and actual.dato.distrito == distrito:
                    return "Participante encontrado. "
            return "No se encontro el participante. "
        return "No hay participantes en la lista."
    
    def eliminar_por_nombre_y_distrito(self):
        while self.head is not None:
            nombre = input("Ingrese nombre: ")
            distrito = int(input("Ingrese distrito: "))
            