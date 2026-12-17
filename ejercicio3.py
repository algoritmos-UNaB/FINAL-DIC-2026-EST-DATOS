class Prueba:
  def __init__(self, codigo, descripcion, dificultad, puntaje_max):
    self.codigo = codigo
    self.descripcion = descripcion
    self.dificultad = dificultad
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
    prueba = self.tope.dato
    self.tope = self.tope.siguiente
    return prueba

#punto c consultar proxima prueba sin quitarla
  def ver_tope(self):
    if self.esta_vacia():
      print("La pila está vacia.")
      return None
    return self.tope.dato

 #punto d mostrar todas sin perder datos ni alterar el orden origianl
  def mostrar(self):
    if self.esta_vacia():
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

#punto e. contar cuantas pruebas superan un nivel de dificultad dado
  def contar_mayor_dificultad(self, nivel):
    if self.esta_vacia():
      return 0

    aux = PilaPruebas()
    contador = 0

    while not self.esta_vacia(): 
      prueba = self.desapilar()
      if prueba.dificultad > nivel:
        contador += 1
      aux.apilar(prueba)

  #restauramos pila original
    while not aux.esta_vacia():
      self.apilar(aux.desapilar())

    return contador


if __name__ == "__main__":
  pila = PilaPruebas()

  #punto a
  pila.apilar(Prueba("P01", "Tiro con arco", 3, 100))
  pila.apilar(Prueba("P02", "Combate cuerpo a cuerpo", 4, 100))
  pila.apilar(Prueba("P03", "Combate de espadas", 2, 80))
  pila.apilar(Prueba("P04", "Primeros Auxilios", 5, 100))

  print("--- Pruebas pendientes (punto d) ---")
  pila.mostrar()
  
  print("\n-- Proxima prueba sin quitar (punto c) ---")
  print(pila.ver_tope())
                     
  print("\n--- Pruebas con dificultad > 3 (punto 3) ---")
  print(pila.contar_mayor_dificultad(3))

  print("\n--- Desapilando la proxima prueba (punto b) ---")
  print("realizando: ", pila.desapilar())

  print("\n--- Pila luego de desapilar ----")
  pila.mostrar()
  

      

  
