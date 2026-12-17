#doblemente enlazadas
class Tributo:
  def __init__(self, id_tributo, nombre, distrito, habilidad, estado="activo"):
    self.id = id_tributo
    self.nombre = nombre
    self.distrito = distrito
    self.habilidad = habilidad
    self.estado = estado

  def __str__(self):
    return (f"ID {self.id} | {self.nombre} (Distrito {self.distrito}) | "
            f"Habilidad: {self.habilidad} | Estado: {self.estado}")


class NodoDoble:
  def __init__(self, tributo):
    self.dato = tributo
    self.anterior = None
    self.siguiente = None


class ListaAlianza:
  def __init__(self):
    self.cabeza = None
    self.cola = None

  # Punto a
  def insertar_final(self, tributo):
    nuevo = NodoDoble(tributo)
    if self.cabeza is None:
      self.cabeza = nuevo
      self.cola = nuevo
    else:
      self.cola.siguiente = nuevo
      nuevo.anterior = self.cola
      self.cola = nuevo

  # punto b.
  def insertar_principio(self, tributo):
    nuevo = NodoDoble(tributo)
    if self.cabeza is None:
      self.cabeza = nuevo
      self.cola = nuevo
    else:
      nuevo.siguiente = self.cabeza
      self.cabeza.anterior = nuevo
      self.cabeza = nuevo

  # punto c:
  def eliminar(self, id_tributo):
    actual = self.cabeza
    while actual is not None:
      if actual.dato.id == id_tributo:
        # si es el único nodo
        if actual == self.cabeza and actual == self.cola:
          self.cabeza = None
          self.cola = None
        # si es la cabeza
        elif actual == self.cabeza:
          self.cabeza = actual.siguiente
          self.cabeza.anterior = None
        # si es la cola
        elif actual == self.cola:
          self.cola = actual.anterior
          self.cola.siguiente = None
        # si está en el medio
        else:
          actual.anterior.siguiente = actual.siguiente
          actual.siguiente.anterior = actual.anterior
        return True
      actual = actual.siguiente
    return False

  # punto d mostrar desde el primero hasta el último
  def mostrar_adelante(self):
    if self.cabeza is None:
      print("La alianza está vacía.")
      return
    actual = self.cabeza
    while actual is not None:
      print(actual.dato)
      actual = actual.siguiente

  # punto e mostrar desde el último hasta el primero
  def mostrar_atras(self):
    if self.cola is None:
      print("La alianza está vacía.")
      return
    actual = self.cola
    while actual is not None:
      print(actual.dato)
      actual = actual.anterior

  # punto f buscar el integrante con mayor nivel de habilidad
  def mayor_habilidad(self):
    if self.cabeza is None:
      return None
    mayor = self.cabeza.dato
    actual = self.cabeza.siguiente
    while actual is not None:
      if actual.dato.habilidad > mayor.habilidad:
        mayor = actual.dato
      actual = actual.siguiente
    return mayor


if __name__ == "__main__":
  alianza = ListaAlianza()

  # Puntos a y b
  alianza.insertar_final(Tributo(1, "Nahuel", 12, 95, "activo"))
  alianza.insertar_final(Tributo(2, "Jorge", 12, 70, "activo"))
  alianza.insertar_principio(Tributo(3, "Edgard", 11, 80, "activo"))
  alianza.insertar_final(Tributo(4, "Tomas", 4, 98, "activo"))

  print("--- Alianza de principio a fin (Punto d) ---")
  alianza.mostrar_adelante()

  print("\n--- Alianza de fin a principio (Punto e) ---")
  alianza.mostrar_atras()

  print("\n--- Tributo con mayor habilidad (Punto f) ---")
  print(alianza.mayor_habilidad())

  print("\n--- Eliminar tributo ID 3 (Punto c) ---")
  print("¿Eliminado?:", alianza.eliminar(3))
  alianza.mostrar_adelante()
