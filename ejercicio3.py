class Prueba:
  def __init__(self, codigo, descripcion, dificultad, puntaje_max):
    self.codigo = codigo
    self.descripcion = descripcion
    self.puntaje_max = puntaje_max

  def __str__(self):
    return (f"[{self.codigo}] {self.descripcion} | "
            f"Dificultad: {self.dificultad} | Puntaje max. {self.puntaje_max}")

class Nodo:
  def __init__(self, prueba):
    self.dato = prueba
    self.siguiente = None

class PilaPruebas:
  def __init__(self):
    self.tope = None

  def esta_vacia(self):
    return self.tope is None

# punto a apilar nueva prueba
  def apilar(self,prueba):
    nuevo = Nodo(prueba)
    nuevo.siguiente = self.tope
    self.tope = nuevo

#punto b desapilar la proxima prueba e informar sus datos
  def desapilar(self):
    if self.esta_vacia():
      print("La pila esta vaciía. No hay pruebas para desapílar.")
      return None
    prueba = self.tope.siguiente
    return prueba

#punto c consultar proxima prueba sin quitarla
  def ver_tope(self):
    if self.esta_vacia()
      print("No hay pruebas pendientes.")
      return

    aux = PilaPruebas()
    #pasamos a la auxiliar mientras mostramos
    while not self.esta_vacia():
      prueba = self.desapilar()
      print(prueba)
      aux.apilar(prueba)

    #restauramos la pila original
    while not aux.esta_vacia():
      self.apilar(aux.desapilar())
      

  
