class Distrito:
  def __init__(self, numero, nombre, actividad, habitantes, tributos):
      self.numero = numero
      self.nombre = nombre
      self.actividad = actividad
      self.habitantes = habitantes
      self.tributos = tributos
      
  def __str__(self):
    return(f"Distrito {self.numero} - {self.nombre} | {self.actividad} | habitantes: {self.habitantes} | tributos. {self.tributos}")


class Nodo:
  def __init__(self, distrito):
    self.dato = distrito
    self.siguiente = None

class ListaDistritos:
  def __init__(self):
    self.cabeza = None
 #punto a
  def insertar_final(self, distrito):
    nuevo = Nodo(distrito)
    if self.cabeza is None:
      self.cabeza = nuevo
      return
    actual = self.cabeza 
    while actual.siguiente is not None:
      actual = actual.siguiente
    actual.siguiente = nuevo
#punto b
  def buscar(self, numero):
    actual = self.cabeza
    while actual is not None: 
      if actual.dato.numero == numero:
        return actual.dato
      actual = actual.siguiente
    return None
#punto c
  def eliminar(self, numero):
    if self.cabeza is None:
      return False
    if self.cabeza.dato.numero == numero:
      self.cabeza = self.cabeza.siguiente
      return True
    actual = self.cabeza
    while actual.siguiente is not None:
      if actual.siguiente.dato.numero == numero:
        actual.siguiente = actual.siguiente.siguiente
        return True
      actual = actual.siguiente
    return False
  #Punto d
  def mostrar(self):
    if self.cabeza is None: 
      print("Lista Vacia")
      return
    actual = self.cabeza
    while actual is not None:
      print(actual.dato)
      actual = actual.siguiente
#punto e
  def mayor_habitantes(self):
    if self.cabeza is None:
      return None
    mayor = self.cabeza.dato
    actual = self.cabeza.siguiente
    while actual is not None:
      if actual.dato.habitantes > mayor.habitantes:
        mayor = actual.dato
      actual = actual.siguiente
    return mayor


if __name__ == "__menu__":
  lista = ListaDistritos()
  #insertar distritos 
  lista.insertar_final(Distrito(1, "Ricos", "Riquezas", 120000, 150))
  lista.insertar_final(Distrito(2, "Produccion", "Productos y armas", 180000, 144))
  lista.insertar_final(Distrito(4, "Minas", "Carbon", 8000, 160)

  #Mostrar todos
  print("--- Distritos registrados ---")
  lista.mostrar()

  #Buscar
  print("\n--- Buscar distrito 4---")
  print(lista.buscar(4))

  print("\n---Buscar distrito inexistente (99) ---")
  print(lista.buscar(99))

  #Mayor cantidad de habitantes 
  print("\n---- Distrito con más habitantes ---")
  print(lista.mayor_habitantes(()

  #Eliminar
  print("\n--- Eliminar distrito 2----")
  print("Eliminado?:", lista.eliminar(2))
  lista.mostrar()
  
