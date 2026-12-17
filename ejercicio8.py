import tempfile
from pathlib import Path

CARPETA = Path(__file__).parent
ARCHIVO_JUEGOS = CARPETA / "juegos.txt"
ARCHIVO_GANADORES = CARPETA / "ganadores.txt"


class Edicion:
    def __init__(self, numero, anio, distrito, ganador, duracion):
        self.numero = numero
        self.anio = anio
        self.distrito = distrito
        self.ganador = ganador
        self.duracion = duracion

    def a_linea(self):
        return f"{self.numero};{self.anio};{self.distrito};{self.ganador};{self.duracion}"

    def __str__(self):
        return (f"Edición {self.numero} | Año {self.anio} | Distrito {self.distrito} | "
                f"Ganador: {self.ganador} | Duración: {self.duracion} días")


def convertir_linea(linea):
    campos = [campo.strip() for campo in linea.split(";")]
    if len(campos) != 5:
        raise ValueError("se esperaban 5 campos")
    numero, anio, distrito, ganador, duracion = campos
    try:
        numero, anio, distrito, duracion = int(numero), int(anio), int(distrito), int(duracion)
    except ValueError:
        raise ValueError("edición, año, distrito y duración deben ser enteros") from None
    if min(numero, anio, distrito, duracion) < 1:
        raise ValueError("los números deben ser mayores que cero")
    if not ganador:
        raise ValueError("falta el nombre del ganador")
    return Edicion(numero, anio, distrito, ganador, duracion)


def leer_ediciones(ruta):
    """Devuelve las ediciones válidas e informa las líneas que se descartan."""
    ediciones = []
    try:
        # utf-8-sig también acepta los archivos que el Bloc de notas guarda con BOM.
        with open(ruta, encoding="utf-8-sig") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                if not linea.strip():
                    continue
                try:
                    ediciones.append(convertir_linea(linea))
                except ValueError as error:
                    print(f"Línea {numero_linea} descartada: {error}")
    except FileNotFoundError:
        print(f"No existe el archivo {ruta}")
        return []
    if not ediciones:
        print("El archivo no contiene ediciones válidas")
    return ediciones


def mostrar_ediciones(ediciones):
    for edicion in ediciones:
        print(edicion)


def edicion_mas_larga(ediciones):
    """Devuelve None si no hay ediciones; si hay empate, la primera."""
    return max(ediciones, key=lambda edicion: edicion.duracion, default=None)


def contar_por_distrito(ediciones, distrito):
    cantidad = 0
    for edicion in ediciones:
        if edicion.distrito == distrito:
            cantidad += 1
    return cantidad


def generar_ganadores(ediciones, ruta):
    """Guarda las ediciones ganadas por el Distrito 12 y devuelve cuántas son."""
    cantidad = 0
    with open(ruta, "w", encoding="utf-8") as archivo:
        for edicion in ediciones:
            if edicion.distrito == 12:
                archivo.write(edicion.a_linea() + "\n")
                cantidad += 1
    return cantidad


def promedio_duracion(ediciones):
    if not ediciones:
        return None
    return sum(edicion.duracion for edicion in ediciones) / len(ediciones)


def pedir_distrito():
    while True:
        try:
            distrito = int(input("Distrito a consultar: "))
        except ValueError:
            distrito = 0
        if distrito > 0:
            return distrito
        print("Debe ingresar un número entero mayor que cero")


def probar():
    archivo_inexistente = CARPETA / "no_existe.txt"
    archivo_prueba = CARPETA / "juegos_prueba.txt"
    archivo_salida = CARPETA / "ganadores_prueba.txt"
    assert leer_ediciones(archivo_inexistente) == []
    # Prueba archivo vacío
    with open(archivo_prueba, "w", encoding="utf-8") as f:
        f.write("")
    assert leer_ediciones(archivo_prueba) == []
    # Prueba archivo con líneas válidas e inválidas
    with open(archivo_prueba, "w", encoding="utf-8") as f:
        f.write(
            "1;1;2;Ana;18\n"
            "línea inválida\n"
            "2;2;doce;Luis;10\n"
            "3;3;12;;10\n"
            "4;4;12;Eva;-5\n"
            "\n"
            "5;5;12;Haymitch;24\n"
        )
    ediciones = leer_ediciones(archivo_prueba)
    assert len(ediciones) == 2
    assert edicion_mas_larga(ediciones).ganador == "Haymitch"
    assert contar_por_distrito(ediciones, 12) == 1
    assert contar_por_distrito(ediciones, 7) == 0
    assert promedio_duracion(ediciones) == 21
    assert generar_ganadores(ediciones, archivo_salida) == 1


def ejecutar():
    ediciones = leer_ediciones(ARCHIVO_JUEGOS)
    if not ediciones:
        return
    print("Ediciones registradas:")
    mostrar_ediciones(ediciones)

    mas_larga = edicion_mas_larga(ediciones)
    print(f"\nGanador de la edición más larga: {mas_larga.ganador} ({mas_larga.duracion} días)")
    print(f"Promedio de duración: {promedio_duracion(ediciones):.2f} días")
    cantidad = generar_ganadores(ediciones, ARCHIVO_GANADORES)
    print(f"Registros guardados en {ARCHIVO_GANADORES.name}: {cantidad}")

    distrito = pedir_distrito()
    print(f"Ediciones ganadas por el distrito {distrito}: {contar_por_distrito(ediciones, distrito)}")


if __name__ == "__main__":
    print("Pruebas (los avisos de error son esperados):")
    probar()
    print("Pruebas correctas\n")
    ejecutar()