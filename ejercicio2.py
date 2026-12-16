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
    
    
