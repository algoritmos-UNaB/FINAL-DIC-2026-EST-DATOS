class Solicitud:
  def __init__(self, numero, tributo, tipo_suministro, cantidad, estado):
    self.numero = numero
    self.tributo = tributo 
    self.tipo_suministro = tipo_suministro
    self.cantidad = cantidad
    self.estado = estado

  def __str__(self):
    return (f"Solicitud #{self.numero} | Tributo: {self.tributo} | "
            f"{self.tipo_suministro} (x{self-cantidad}) | Estado: {self.estado}")

class nodo:
  def __init__ (self, solicitud):
    self.dato = solicitud
    self.siguiente = None

class ColaSolicitudes: 
  def __init__(self):
    self.frente = None
    self.final = None

  def esta_vacia(self):
    return self.frente is None

#Punto a, encolar una nueva solicitud al final

  def encolar(self, solicitud):
    nuevo = Nodo(solicitud)
    if self.esta_vacia():
      self.frente = nuevo
      self.final = nuevo
    else:
      self.final.siguiente = nuevo
      self.final = nuevo

#punto b, desencolar la soliciutd mas antigua
  def atender(self):
    if self.esta_vacia():
      print("La cola está vacia. No hay solicitudes para atender.")
      return None
    solicitud = self.frente.dato
    self.frente = self.frente.siguiente
    #Si se elimino el ultimo elemnto final tambien pasa a None
    if self.frente is None:
      self.final
    return solicitud

#punto c: consultar la proxima solicitud sin eliminarla
  def ver_fremte(self):
    if self.esta_vacia()
      print("La cola esta vacia.")
      return None
    return self.frente.dato

#punto d: msotrar todas la solicitudes pendientes
  def mostrar(self):
    if self.esta_vacia():
      print("No hay solicitudes pendientes.")
      return
    actual = self.frente
    while actual is not None:
      print(actual.dato)
      actual = actual.siguiente
    
