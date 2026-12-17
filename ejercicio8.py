from pathlib import Path


RUTA_BASE = Path(__file__).resolve().parent
ARCHIVO_JUEGOS = RUTA_BASE / "juegos.txt"
ARCHIVO_GANADORES = RUTA_BASE / "ganadores.txt"

DATOS_EJEMPLO = [
    "1;1;2;Tributo_Distrito_2;18",
    "2;2;4;Tributo_Distrito_4;21",
    "3;3;11;Tributo_Distrito_11;16",
    "4;4;12;Tributo_Distrito_12;23",
    "5;5;7;Tributo_Distrito_7;19",
]


def asegurar_archivo_ejemplo(ruta_archivo):
    if not ruta_archivo.exists():
        with ruta_archivo.open("w", encoding="utf-8") as archivo:
            for linea in DATOS_EJEMPLO:
                archivo.write(linea + "\n")
        print(f"No existia '{ruta_archivo.name}'. Se creo un archivo de ejemplo para probar.")


def leer_ediciones(ruta_archivo):
    if not ruta_archivo.exists():
        print(f"Error: el archivo '{ruta_archivo.name}' no existe.")
        return None

    ediciones = []
    with ruta_archivo.open("r", encoding="utf-8") as archivo:
        for num_linea, linea in enumerate(archivo, start=1):
            contenido = linea.strip()
            if not contenido:
                continue

            partes = contenido.split(";")
            if len(partes) != 5:
                print(f"Linea {num_linea} ignorada (cantidad de campos invalida): {contenido}")
                continue

            edicion_str, anio_str, distrito_str, nombre_ganador, duracion_str = [
                p.strip() for p in partes
            ]

            try:
                edicion = int(edicion_str)
                anio = int(anio_str)
                distrito_ganador = int(distrito_str)
                duracion_dias = int(duracion_str)
            except ValueError:
                print(f"Linea {num_linea} ignorada (valores numericos invalidos): {contenido}")
                continue

            if (
                edicion <= 0
                or anio <= 0
                or distrito_ganador <= 0
                or duracion_dias <= 0
                or nombre_ganador == ""
            ):
                print(f"Linea {num_linea} ignorada (datos fuera de rango o vacios): {contenido}")
                continue

            ediciones.append(
                {
                    "edicion": edicion,
                    "anio": anio,
                    "distrito_ganador": distrito_ganador,
                    "nombre_ganador": nombre_ganador,
                    "duracion_dias": duracion_dias,
                    "linea_original": contenido,
                }
            )

    if not ediciones:
        print(f"El archivo '{ruta_archivo.name}' esta vacio o no contiene registros validos.")
        return []

    return ediciones


# a. Leer el archivo y mostrar todas las ediciones registradas.
def mostrar_ediciones(ediciones):
    print("\n--- Ediciones registradas ---")
    for reg in ediciones:
        print(
            f"Edicion: {reg['edicion']} | Anio: {reg['anio']} | "
            f"Distrito ganador: {reg['distrito_ganador']} | "
            f"Ganador: {reg['nombre_ganador']} | Duracion: {reg['duracion_dias']} dias"
        )


# b. Informar que tributo gano la edicion que tuvo mayor duracion.
def ganador_mayor_duracion(ediciones):
    mayor = ediciones[0]
    for reg in ediciones[1:]:
        if reg["duracion_dias"] > mayor["duracion_dias"]:
            mayor = reg

    print(
        f"\nEdicion de mayor duracion: Edicion {mayor['edicion']} "
        f"({mayor['duracion_dias']} dias) - Ganador: {mayor['nombre_ganador']} "
        f"(Distrito {mayor['distrito_ganador']})"
    )
    return mayor


# c. Calcular cuantas ediciones fueron ganadas por tributos de un distrito ingresado por teclado.
def contar_victorias_distrito(ediciones):
    while True:
        entrada = input("\nIngrese el numero de distrito a consultar: ").strip()
        try:
            distrito = int(entrada)
            if distrito <= 0:
                print("Ingrese un numero de distrito positivo.")
                continue
            break
        except ValueError:
            print("Entrada invalida. Ingrese un numero entero.")

    cantidad = sum(1 for reg in ediciones if reg["distrito_ganador"] == distrito)
    print(f"Ediciones ganadas por el Distrito {distrito}: {cantidad}")
    return cantidad


# d. Generar un archivo llamado ganadores.txt que contenga unicamente los registros
# de las ediciones ganadas por tributos del Distrito 12.
def generar_archivo_distrito_12(ediciones, ruta_salida):
    registros_d12 = [reg for reg in ediciones if reg["distrito_ganador"] == 12]

    with ruta_salida.open("w", encoding="utf-8") as archivo:
        for reg in registros_d12:
            archivo.write(reg["linea_original"] + "\n")

    print(
        f"\nArchivo '{ruta_salida.name}' generado con {len(registros_d12)} "
        f"registro(s) del Distrito 12."
    )
    return registros_d12


# e. Mostrar el promedio de duracion de todas las ediciones registradas.
def mostrar_promedio_duracion(ediciones):
    promedio = sum(reg["duracion_dias"] for reg in ediciones) / len(ediciones)
    print(f"\nPromedio de duracion de las ediciones: {promedio:.2f} dias")
    return promedio


def ejecutar_programa():
    asegurar_archivo_ejemplo(ARCHIVO_JUEGOS)
    ediciones = leer_ediciones(ARCHIVO_JUEGOS)

    if not ediciones:
        return

    mostrar_ediciones(ediciones)
    ganador_mayor_duracion(ediciones)
    contar_victorias_distrito(ediciones)
    generar_archivo_distrito_12(ediciones, ARCHIVO_GANADORES)
    mostrar_promedio_duracion(ediciones)


if __name__ == "__main__":
    ejecutar_programa()