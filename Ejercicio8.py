# Ejercicio 8 -- El archivo histórico de los Juegos **Estructura: Archivos**

from pathlib import Path

CARPETA = Path(__file__).parent
ENTRADA = CARPETA / "juegos.txt"
SALIDA = CARPETA / "ganadores.txt"


def validar_linea(linea):
    """Convierte una línea en un diccionario. Lanza ValueError si es inválida."""
    campos = [campo.strip() for campo in linea.split(";")]
    if len(campos) != 5:
        raise ValueError("debe tener 5 campos")

    edicion, anio, distrito, nombre, duracion = campos
    try:
        edicion, anio, distrito, duracion = map(int, (edicion, anio, distrito, duracion))
    except ValueError:
        raise ValueError("edición, año, distrito y duración deben ser enteros")

    if edicion <= 0 or anio <= 0 or duracion <= 0:
        raise ValueError("edición, año y duración deben ser positivos")
    if not 1 <= distrito <= 12:
        raise ValueError("el distrito debe estar entre 1 y 12")
    if not nombre:
        raise ValueError("falta el nombre del ganador")

    return {"edicion": edicion, "anio": anio, "distrito": distrito,
            "nombre": nombre, "duracion": duracion}


def leer_juegos(ruta):
    """Devuelve la lista de registros válidos (vacía si no se puede leer)."""
    registros = []
    ediciones = set()
    try:
        with open(ruta, "r", encoding="utf-8-sig") as archivo:
            for numero, linea in enumerate(archivo, start=1):
                if not linea.strip():
                    continue
                try:
                    registro = validar_linea(linea)
                    if registro["edicion"] in ediciones:
                        raise ValueError("edición repetida")
                except ValueError as error:
                    print(f"Línea {numero} ignorada: {error}.")
                    continue
                ediciones.add(registro["edicion"])
                registros.append(registro)
    except FileNotFoundError:
        print(f"Error: no existe el archivo {ruta.name}.")
    except (OSError, UnicodeDecodeError) as error:
        print(f"Error al leer {ruta.name}: {error}")
    return registros


def formatear(r):
    return (f"Edición {r['edicion']} | Año {r['anio']} | Distrito {r['distrito']} | "
            f"Ganador: {r['nombre']} | Duración: {r['duracion']} días")


# a) Mostrar todas las ediciones
def mostrar_ediciones(registros):
    for registro in registros:
        print(formatear(registro))


# b) Ganador(es) de la edición más larga
def mostrar_mas_larga(registros):
    maxima = max(r["duracion"] for r in registros)
    for r in registros:
        if r["duracion"] == maxima:
            print(f"{r['nombre']} ganó la edición {r['edicion']} ({maxima} días).")


# c) Cantidad de victorias de un distrito
def contar_por_distrito(registros, distrito):
    return sum(1 for r in registros if r["distrito"] == distrito)


def pedir_distrito():
    while True:
        try:
            distrito = int(input("Ingrese un distrito (1-12): "))
            if 1 <= distrito <= 12:
                return distrito
        except ValueError:
            pass
        print("Valor inválido.")


# d) Generar ganadores.txt con el Distrito 12
def generar_ganadores(registros, ruta, distrito=12):
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            for r in registros:
                if r["distrito"] == distrito:
                    archivo.write(f"{r['edicion']};{r['anio']};{r['distrito']};"
                                  f"{r['nombre']};{r['duracion']}\n")
        print(f"Archivo {ruta.name} generado.")
    except OSError as error:
        print(f"Error al escribir {ruta.name}: {error}")


# e) Promedio de duración
def promedio_duracion(registros):
    return sum(r["duracion"] for r in registros) / len(registros)


def main():
    registros = leer_juegos(ENTRADA)
    if not registros:
        print("No hay registros válidos para procesar.")
        return

    print("\n--- Ediciones registradas ---")
    mostrar_ediciones(registros)

    print("\n--- Edición de mayor duración ---")
    mostrar_mas_larga(registros)

    print("\n--- Victorias por distrito ---")
    distrito = pedir_distrito()
    print(f"Ediciones ganadas por el Distrito {distrito}: "
          f"{contar_por_distrito(registros, distrito)}")

    print("\n--- Ganadores del Distrito 12 ---")
    generar_ganadores(registros, SALIDA)

    print(f"\nDuración promedio: {promedio_duracion(registros):.2f} días")


if __name__ == "__main__":
    main()