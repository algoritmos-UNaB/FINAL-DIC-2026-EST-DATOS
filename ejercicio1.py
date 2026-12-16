# Estructura: Lista simplemente enlazada

# El Capitolio necesita mantener un registro dinámico de los distritos de Panem. De cada distrito se conoce:

# Número identificador.
# Nombre.
# Actividad productiva principal.
# Cantidad de habitantes.
# Cantidad de tributos que aportó históricamente.
# Implementar una lista simplemente enlazada para almacenar los distritos.

# Desarrollar las siguientes operaciones:

# a. Insertar un distrito al final de la lista.
# b. Buscar un distrito por su número identificador e informar sus datos.
# c. Eliminar un distrito a partir de su número identificador.
# d. Mostrar todos los distritos registrados.
# e. Informar cuál es el distrito con mayor cantidad de habitantes.

# Consideraciones: no se permite utilizar list de Python para almacenar los distritos. La lista debe construirse mediante nodos enlazados.

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
    
class Distrito:
    def __init__(self, numero, nombre, actividad, habitantes, tributos):
        self.numero = numero
        self.nombre = nombre
        self.actividad = actividad
        self.habitantes = habitantes
        self.tributos = tributos

    def __str__(self):
        return f"Distrito:\nNombre: {self.nombre}\nNumero: {self.numero}\nActividad: {self.actividad}\nHabitantes: {self.habitantes}\nTributos: {self.tributos}"



class ListaDistritos:
    def __init__(self):
        self.head = None
    
    def insertar_distrito_al_final(self):
        numero = int(input("Numero de distrito: "))
        nombre = input("Nombre: ")
        actividad = input("Actividad: ")
        habitantes = int(input("Habitantes: "))
        tributos = int(input("Tributos: "))
        distrito = Distrito(numero, nombre, actividad, habitantes, tributos)
        nuevo = Nodo(distrito)
        if self.head is None:
            self.head = nuevo
        else:
            actual = self.head
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def mostrar_todos(self):
        if self.head is None:
            return "No hay distritos en la lista. "
        else:
            actual = self.head
            while actual:
                print (actual.dato)
                actual = actual.siguiente
    
    def buscar_por_numero(self):
        if self.head is not None:
            numero = int(input("Ingrese numero de distrito a buscar: "))
            actual = self.head
            while actual:
                if actual.dato.numero == numero:
                    return f"Distrito encontrado: {actual.dato}"
                else:
                    actual = actual.siguiente
            return "No se encontro el distrito. "
        else:
            return "No hay distritos en la lista. "

    def eliminar_distrito(self):
        if self.head is None:
            return "No hay distritos en la lista. "
        else:
            numero = int(input("Ingrese numero de distrito a eliminar:"))
            actual = self.head
            anterior = None
            while actual:
                if actual.dato.numero == numero:
                    if anterior is None:
                        self.head = actual.siguiente
                        return f"Distrito {actual.dato} eliminado. "
                    else:
                        anterior.siguiente = actual.siguiente
                        return f"Distrito {actual.dato} eliminado. "
                else:
                    anterior = actual
                    actual = actual.siguiente
            return "El distrito buscado no existe. "
    
    def distrito_con_mas_habitantes(self):
        if self.head is None:
            return "No hay distritos en la lista. "
        else:
            mayor = self.head.dato
            actual = self.head.siguiente
            while actual:
                if actual.dato.habitantes > mayor.habitantes:
                    mayor = actual.dato
                actual = actual.siguiente
            return f"El mayor es: {mayor}"