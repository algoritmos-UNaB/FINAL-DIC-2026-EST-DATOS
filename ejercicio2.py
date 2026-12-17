#La cosecha
class Participante:
  def __init__(self, nombre, edad, distrito, inscripciones):
    self.nombre = nombre
    self.edad = edad
    self.distrito = distrito
    self.inscripciones = inscripciones

  def __str__(self):
    return(f"Distrito {self.distrito} | {self.nombre} | {self.edad} años) |"
           f"Inscripciones: {self.inscripciones}")

class Nodo:
  def __init__(self, participante):
    self.dato = participante
    self.siguiente = None


class ListaCosecha:
  def __init__(self):
    self.cabeza = None

#punto a
  def registrar_ordenado(self, participante):
    nuevo = Nodo(participante)
    clave_nueva = (participante.distrito, participante.edad)

    #Lista vacia o vuelve al principio (antes que la cabeza)
    if self.cabeza is None or clave_nueva < (self.cabeza.dato.distrito, self.cabeza.dato.edad):
      nuevo.siguiente = self.cabeza
      self.cabeza = nuevo
      return

    #Insertar en el medio o al final
    actual = self.cabeza
    while (actual.siguiente is not None and
           (actual.siguiente.dato.distrito, actual.siguiente.dato.edad) <= clave_nueva):
      actual = actual.siguiente

    nuevo.siguiente = actual.siguiente
    actual.siguiente = nuevo

  #Buscar e informar a todos los participantes del distrito
  def buscar_por_distrito(self,distrito):
    encontrados = False
    actual = self.cabeza
    while actual is not None:
      if actual.dato.distrito == distrito:
        print(actual.dato)
        encontrados = True
      actual = actual.siguiente
    if not encontrados:
      print(f"No hay participantes registrados enel distrito {distrito}.")
      
    # Buscar participante por nombre y distrito
  def buscar_participante(self, nombre, distrito):
    actual = self.cabeza
    while actual is not None: 
      if (actual.dato.nombre.lower() == nombre.lower() and 
          actual.dato.distrito == distrito):
          return actual.dato
      actual = actual.siguiente
    return None


 #Eliminar participante por nombre y distrito
  def eliminar(self, nombre, distrito):
    if self.cabeza is None:
      return False

    if (self.cabeza.dato.nombre.lower() == nombre.lower() and
        self.cabeza.dato.distrito == distrito):
      self.cabeza = self.cabeza.siguiente
      return True

    actual = self.cabeza
    while actual.siguiente is not None:
      if (actual.siguiente.dato.nombre.lower() == nombre.lower() and
          actual.siguiente.dato.distrito == distrito):
        actual.siguiente = actual.siguiente.siguiente
        return True
      actual = actual.siguiente
    return False

  # Punto e: Contar cuántos tienen más de una inscripción
  def contar_multiples_inscripciones(self):
    contador = 0
    actual = self.cabeza
    while actual is not None:
      if actual.dato.inscripciones > 1:
        contador += 1
      actual = actual.siguiente
    return contador

  # Auxiliar para verificar el orden completo
  def mostrar(self):
    if self.cabeza is None:
      print("Lista Vacía")
      return
    actual = self.cabeza
    while actual is not None:
      print(actual.dato)
      actual = actual.siguiente

if __name__ == "__main__":
  cosecha = ListaCosecha()  


  #probar inserción principio, medio y final
  cosecha.registrar_ordenado(Participante("Eduardo", 14, 12, 30))
  cosecha.registrar_ordenado(Participante("Jose", 13, 12, 3))
  cosecha.registrar_ordenado(Participante("Monica", 12, 12, 1))
  cosecha.registrar_ordenado(Participante("Nahuel", 7, 2, 2))
  cosecha.registrar_ordenado(Participante("Minerva", 14, 12, 30))

  print("--- Lista ordenada (por distrito y edad) ---")
  cosecha.mostrar()

  print("\n--- PArticipantes del distrito 12 (punto b) ---")
  cosecha.buscar_por_distrito(12)

  print("\n--- Buscar a Eduardo del distrito 12 (punto c) ---")
  print(cosecha.buscar_participante("Eduardo", 12))

  print("\n--- Cantidad con más de 1 inscripción (Punto e) ---")
  print(cosecha.contar_multiples_inscripciones())

  print("\n--- Eliminar a Monica del Distrito 12 (Punto d) ---")
  print("¿Eliminada?:", cosecha.eliminar("Monica", 12))
  cosecha.mostrar()

