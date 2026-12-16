class Distrito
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

  def insertar_final(self, distrito):
    nuevo = Nodo(distrito)
    if self.cabeza is None:
      self.cabeza = nuevo
      return
    actual = self.cabeza 
    while actual.siguiente is not None:
      actual = actual.siguiente
    actual.siguiente = nuevo
