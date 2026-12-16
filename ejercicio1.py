
class Distrito
  def __init__(self):

  def __str__(self):
    return(f"Distrito")


class Nodo:
  def __init__(self, distrito):
    self.dato = distrito
    self.siguiente = None

class ListaDistritos:
  def __init__(self):
    self.cabeza = None
    
