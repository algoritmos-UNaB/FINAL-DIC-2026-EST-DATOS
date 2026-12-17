import os


def _texto_valido(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor.strip()


def _entero_valido(valor, campo, minimo=1):
    if not isinstance(valor, int) or isinstance(valor, bool) or valor < minimo:
        raise ValueError(f"El campo '{campo}' debe ser un entero >= {minimo}.")
    return valor


class EdicionJuego:
    def __init__(self, edicion, anio, distrito_ganador, nombre_ganador, duracion_dias):
        self.edicion = _entero_valido(edicion, "edicion", minimo=1)
        self.anio = _entero_valido(anio, "anio", minimo=1)
        self.distrito_ganador = _entero_valido(distrito_ganador, "distrito_ganador", minimo=1)
        self.nombre_ganador = _texto_valido(nombre_ganador, "nombre_ganador")
        self.duracion_dias = _entero_valido(duracion_dias, "duracion_dias", minimo=1)

    def a_linea_csv(self):
        return f"{self.edicion};{self.anio};{self.distrito_ganador};{self.nombre_ganador};{self.duracion_dias}"

    def __str__(self):
        return (
            f"Edición #{self.edicion} (Año {self.anio}) | "
            f"Ganador: {self.nombre_ganador} (Distrito {self.distrito_ganador:02d}) | "
            f"Duración: {self.duracion_dias} días"
        )


class NodoEdicion:
    def __init__(self, edicion_juego):
        self.dato = edicion_juego
        self.siguiente = None


class ArchivoHistoricoJuegos:
    def __init__(self, nombre_archivo="juegos.txt"):
        carpeta_actual = os.path.dirname(os.path.abspath(__file__))
        self.ruta_archivo = os.path.join(carpeta_actual, nombre_archivo)
        self.carpeta_base = carpeta_actual
        self.cabeza = None
        self.cola = None
        self.tamanio = 0

    def esta_vacio(self):
        return self.cabeza is None

    def _agregar_registro(self, edicion_juego):
        nuevo = NodoEdicion(edicion_juego)
        if self.esta_vacio():
            self.cabeza = self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamanio += 1

    def cargar_desde_archivo(self):
        self.cabeza = self.cola = None
        self.tamanio = 0

        if not os.path.exists(self.ruta_archivo):
            print(f"Error: no se encontró el archivo '{self.ruta_archivo}'.")
            return False

        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
                for num_linea, linea in enumerate(archivo, start=1):
                    linea_limpia = linea.strip()
                    if not linea_limpia:
                        continue

                    partes = linea_limpia.split(";")
                    if len(partes) != 5:
                        print(f"Advertencia (línea {num_linea}): formato inválido, se omite.")
                        continue

                    try:
                        edicion = int(partes[0].strip())
                        anio = int(partes[1].strip())
                        distrito = int(partes[2].strip())
                        ganador = partes[3].strip()
                        duracion = int(partes[4].strip())

                        registro = EdicionJuego(edicion, anio, distrito, ganador, duracion)
                        self._agregar_registro(registro)
                    except ValueError as err:
                        print(f"Advertencia (línea {num_linea}): dato inválido ({err}), se omite.")
        except OSError as err:
            print(f"Error al leer el archivo: {err}")
            return False

        if self.esta_vacio():
            print("El archivo existe pero está vacío o no contiene registros válidos.")
            return False

        return True

    def mostrar_ediciones(self):
        if self.esta_vacio():
            print("No hay ediciones registradas para mostrar.")
            return

        print(f"Historial de los Juegos ({self.tamanio} ediciones):")
        actual = self.cabeza
        while actual is not None:
            print(f"  - {actual.dato}")
            actual = actual.siguiente

    def ganador_mayor_duracion(self):
        if self.esta_vacio():
            print("No hay ediciones cargadas para determinar la mayor duración.")
            return None

        mayor = self.cabeza.dato
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.duracion_dias > mayor.duracion_dias:
                mayor = actual.dato
            actual = actual.siguiente

        print(
            f"Mayor duración: {mayor.nombre_ganador} (Distrito {mayor.distrito_ganador}) "
            f"en la Edición #{mayor.edicion} con {mayor.duracion_dias} días."
        )
        return mayor

    def contar_victorias_distrito(self, distrito):
        if not isinstance(distrito, int) or isinstance(distrito, bool) or distrito <= 0:
            print("Error: el número de distrito debe ser un entero positivo.")
            return 0
        if self.esta_vacio():
            print("No hay ediciones cargadas para consultar victorias.")
            return 0

        contador = 0
        actual = self.cabeza
        while actual is not None:
            if actual.dato.distrito_ganador == distrito:
                contador += 1
            actual = actual.siguiente

        print(f"Ediciones ganadas por el Distrito {distrito}: {contador}")
        return contador

    def exportar_ganadores_distrito_12(self, nombre_salida="ganadores.txt"):
        if self.esta_vacio():
            print("No hay ediciones cargadas para exportar.")
            return 0

        ruta_salida = os.path.join(self.carpeta_base, nombre_salida)
        exportados = 0

        try:
            with open(ruta_salida, "w", encoding="utf-8") as salida:
                actual = self.cabeza
                while actual is not None:
                    if actual.dato.distrito_ganador == 12:
                        salida.write(actual.dato.a_linea_csv() + "\n")
                        exportados += 1
                    actual = actual.siguiente
        except OSError as err:
            print(f"Error al escribir '{nombre_salida}': {err}")
            return 0

        print(f"Archivo '{nombre_salida}' generado correctamente ({exportados} registros del Distrito 12).")
        return exportados

    def promedio_duracion(self):
        if self.esta_vacio():
            print("No hay ediciones cargadas para calcular el promedio de duración.")
            return 0.0

        suma_dias = 0
        actual = self.cabeza
        while actual is not None:
            suma_dias += actual.dato.duracion_dias
            actual = actual.siguiente

        promedio = suma_dias / self.tamanio
        print(f"Promedio de duración de las ediciones: {promedio:.2f} días.")
        return promedio


if __name__ == "__main__":
    print("--- Prueba con archivo inexistente ---")
    historico_inexistente = ArchivoHistoricoJuegos("no_existe.txt")
    historico_inexistente.cargar_desde_archivo()
    historico_inexistente.mostrar_ediciones()

    print("\n--- Carga desde juegos.txt ---")
    historico = ArchivoHistoricoJuegos("juegos.txt")
    if historico.cargar_desde_archivo():
        historico.mostrar_ediciones()

        print("\n--- Edición de mayor duración y promedio ---")
        historico.ganador_mayor_duracion()
        historico.promedio_duracion()

        print("\n--- Exportación de ganadores del Distrito 12 ---")
        historico.exportar_ganadores_distrito_12("ganadores.txt")

        print("\n--- Consulta de victorias por distrito (ingreso por teclado) ---")
        entrada = input("Ingrese el número de distrito a consultar: ").strip()
        if entrada.isdigit() and int(entrada) > 0:
            historico.contar_victorias_distrito(int(entrada))
        else:
            print("Entrada inválida: debe ingresar un número de distrito entero positivo.")