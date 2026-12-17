class Sector:
  def __init__(self, codigo, nombre, tipo_terreno, peligrosidad):
    self.codigo = codigo
    self.nombre = nombre
    self.tipo_terreno = tipo_terreno
    self.peligrosidad = peligrosidad

  def __str__(self):
    return f"sector {self.codigo} - {self.nombre} | {self.tipo_terreno} | peligrosidad: {self.peligrosidad}"


class NodoArbol:
  def __init__(self, sector):
    self.dato = sector
    self.izq = None
    self.der = None


class ArbolSectores:
  def __init__(self):
    self.raiz = None

  # punto a: insertar sector
  def insertar(self, sector):
    if self.raiz is None:
      self.raiz = NodoArbol(sector)
    else:
      self._insertar_rec(self.raiz, sector)

  def _insertar_rec(self, actual, sector):
    if sector.codigo < actual.dato.codigo:
      if actual.izq is None:
        actual.izq = NodoArbol(sector)
      else:
        self._insertar_rec(actual.izq, sector)
    elif sector.codigo > actual.dato.codigo:
      if actual.der is None:
        actual.der = NodoArbol(sector)
      else:
        self._insertar_rec(actual.der, sector)

  # punto b: buscar por codigo
  def buscar(self, codigo):
    return self._buscar_rec(self.raiz, codigo)

  def _buscar_rec(self, actual, codigo):
    if actual is None:
      return None
    if codigo == actual.dato.codigo:
      return actual.dato
    if codigo < actual.dato.codigo:
      return self._buscar_rec(actual.izq, codigo)
    return self._buscar_rec(actual.der, codigo)

  # punto c: recorrido inorden
  def inorden(self):
    if self.raiz is None:
      print("arbol vacio")
      return
    self._inorden_rec(self.raiz)

  def _inorden_rec(self, actual):
    if actual is not None:
      self._inorden_rec(actual.izq)
      print(actual.dato.codigo)
      self._inorden_rec(actual.der)

  # punto d: recorrido preorden
  def preorden(self):
    if self.raiz is None:
      print("arbol vacio")
      return
    self._preorden_rec(self.raiz)

  def _preorden_rec(self, actual):
    if actual is not None:
      print(actual.dato.codigo)
      self._preorden_rec(actual.izq)
      self._preorden_rec(actual.der)

  # punto e: contar nodos hoja
  def contar_hojas(self):
    return self._contar_hojas_rec(self.raiz)

  def _contar_hojas_rec(self, actual):
    if actual is None:
      return 0
    if actual.izq is None and actual.der is None:
      return 1
    return self._contar_hojas_rec(actual.izq) + self._contar_hojas_rec(actual.der)

  # punto f: codigo minimo y maximo
  def minimo(self):
    if self.raiz is None:
      return None
    actual = self.raiz
    while actual.izq is not None:
      actual = actual.izq
    return actual.dato

  def maximo(self):
    if self.raiz is None:
      return None
    actual = self.raiz
    while actual.der is not None:
      actual = actual.der
    return actual.dato


if __name__ == "__main__":
  arbol = ArbolSectores()

  arbol.insertar(Sector(50, "bosque norte", "bosque", 3))
  arbol.insertar(Sector(30, "lago", "agua", 2))
  arbol.insertar(Sector(70, "pantano", "humedal", 5))
  arbol.insertar(Sector(20, "pradera", "llanura", 1))
  arbol.insertar(Sector(40, "cueva", "roca", 4))
  arbol.insertar(Sector(60, "montana", "altura", 4))
  arbol.insertar(Sector(80, "volcan", "fuego", 5))

  print("--- recorrido inorden ---")
  arbol.inorden()

  print("\n--- recorrido preorden ---")
  arbol.preorden()

  print("\n--- buscar sector 40 ---")
  print(arbol.buscar(40))

  print("\n--- cantidad de hojas ---")
  print(arbol.contar_hojas())

  print("\n--- sector minimo y maximo ---")
  print("minimo:", arbol.minimo())
  print("maximo:", arbol.maximo())
