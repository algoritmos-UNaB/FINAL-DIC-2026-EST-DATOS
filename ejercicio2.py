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
