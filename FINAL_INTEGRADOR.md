# FINAL INTEGRADOR -- ESTRUCTURAS DE DATOS

## Los Juegos del Hambre: Sistema de administración de Panem

**Carrera:** Tecnicatura en Programacion
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Asignatura:** Estructuras de Datos\
**Estudiante:** Lautaro Espinosa
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**Fecha:** 16/12/2026
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

-   **Modalidad:** Individual.
-   **Lenguaje:** Python 3.
-   **Cantidad de ejercicios:** 10.
-   **Puntaje:** 10 puntos por ejercicio. Total: 100 puntos.

------------------------------------------------------------------------

## Contexto general

El Capitolio ha decidido modernizar el sistema informático que
administra los Juegos del Hambre. Para ello, necesita desarrollar un
conjunto de módulos que permitan registrar tributos, administrar
distritos, gestionar suministros, controlar alianzas y simular distintos
acontecimientos dentro de la arena.

Cada ejercicio representa una etapa de este sistema. Todos comparten el
universo narrativo de *Los Juegos del Hambre*, pero deben resolverse de
acuerdo con los requerimientos particulares de cada consigna.

## Condiciones generales de resolución

1.  Resolver los ejercicios utilizando Python 3.
2.  Definir las clases y estructuras de datos que sean necesarias.
3.  Cuando se solicite implementar una estructura, deberá desarrollarse
    manualmente mediante nodos y enlaces. No se permite reemplazarla por
    una lista de Python ni utilizar módulos que resuelvan directamente
    el comportamiento solicitado.
4.  Se permite utilizar listas, tuplas o diccionarios auxiliares
    únicamente cuando la consigna no exija implementar manualmente esa
    estructura.
5.  Validar los datos de entrada y contemplar los casos en los que la
    estructura esté vacía, tenga un solo elemento o no encuentre el dato
    solicitado.
6.  Cada ejercicio debe poder probarse de manera independiente.
7.  Incluir ejemplos de ejecución o pruebas que permitan verificar el
    funcionamiento.
8.  Utilizar nombres descriptivos y comentarios cuando ayuden a
    comprender la resolución.

------------------------------------------------------------------------

# Ejercicio 1 -- El registro de los distritos

**Estructura: Lista simplemente enlazada**

El Capitolio necesita mantener un registro dinámico de los distritos de
Panem. De cada distrito se conoce:

-   Número identificador.
-   Nombre.
-   Actividad productiva principal.
-   Cantidad de habitantes.
-   Cantidad de tributos que aportó históricamente.

Implementar una lista simplemente enlazada para almacenar los distritos.

Desarrollar las siguientes operaciones:

a.  Insertar un distrito al final de la lista.\
b.  Buscar un distrito por su número identificador e informar sus
    datos.\
c.  Eliminar un distrito a partir de su número identificador.\
d.  Mostrar todos los distritos registrados.\
e.  Informar cuál es el distrito con mayor cantidad de habitantes.

**Consideraciones:** no se permite utilizar `list` de Python para
almacenar los distritos. La lista debe construirse mediante nodos
enlazados.

------------------------------------------------------------------------

# Ejercicio 2 -- La cosecha

**Estructura: Lista simplemente enlazada ordenada**

Durante la ceremonia de la cosecha se registran los posibles tributos de
cada distrito. De cada participante se conoce:

-   Nombre.
-   Edad.
-   Distrito.
-   Cantidad de veces que su nombre fue ingresado en la cosecha.

Implementar una lista simplemente enlazada que mantenga a los
participantes ordenados por distrito y, dentro de cada distrito, por
edad ascendente.

Desarrollar las siguientes operaciones:

a.  Registrar un nuevo participante respetando el orden establecido.\
b.  Buscar e informar todos los participantes de un distrito
    determinado.\
c.  Buscar un participante por nombre y distrito.\
d.  Eliminar de la lista a un participante identificado por nombre y
    distrito.\
e.  Informar cuántos participantes tienen más de una inscripción en la
    cosecha.

**Consideraciones:** resolver la inserción ordenada mediante el
recorrido y manipulación de enlaces. Contemplar inserciones al
principio, en el medio y al final.

------------------------------------------------------------------------

# Ejercicio 3 -- El entrenamiento de los tributos

**Estructura: Pila enlazada**

Los tributos deben realizar distintas pruebas de entrenamiento antes de
ingresar a la arena. El sistema registra las pruebas que cada
participante tiene pendientes. La última prueba asignada es la primera
que debe realizarse.

De cada prueba se conoce:

-   Código.
-   Descripción.
-   Nivel de dificultad.
-   Puntaje máximo.

Implementar una pila para administrar las pruebas de entrenamiento de un
tributo.

Desarrollar las siguientes operaciones:

a.  Apilar una nueva prueba.\
b.  Desapilar la prueba que corresponde realizar a continuación e
    informar sus datos.\
c.  Consultar cuál es la próxima prueba sin quitarla de la pila.\
d.  Mostrar todas las pruebas pendientes sin perder la información
    almacenada ni alterar el orden original de la pila.\
e.  Informar cuántas pruebas tienen un nivel de dificultad superior a un
    valor recibido como parámetro.

**Consideraciones:** implementar la pila mediante nodos enlazados. Si se
utilizan pilas auxiliares, deben restaurarse los elementos de la pila
original al finalizar la operación.

------------------------------------------------------------------------

# Ejercicio 4 -- El depósito de suministros

**Estructura: Cola enlazada**

Los organizadores de los Juegos reciben solicitudes de suministros desde
distintos sectores de la arena. Las solicitudes se atienden en el orden
en que fueron recibidas.

De cada solicitud se conoce:

-   Número de solicitud.
-   Tributo que la realizó.
-   Tipo de suministro.
-   Cantidad solicitada.
-   Estado de la solicitud.

Implementar una cola para administrar las solicitudes.

Desarrollar las siguientes operaciones:

a.  Encolar una nueva solicitud.\
b.  Atender la solicitud más antigua, quitándola de la cola.\
c.  Consultar la próxima solicitud que será atendida sin eliminarla.\
d.  Mostrar todas las solicitudes pendientes.\
e.  Contar cuántas solicitudes corresponden a un tributo determinado.

**Consideraciones:** implementar la cola mediante nodos enlazados,
manteniendo referencias al frente y al final. Contemplar correctamente
el caso en que se elimina el último elemento.

------------------------------------------------------------------------

# Ejercicio 5 -- Alianzas en la arena

**Estructura: Lista doblemente enlazada**

Una vez iniciados los Juegos, algunos tributos forman alianzas para
aumentar sus posibilidades de supervivencia. El sistema debe mantener el
registro de los integrantes de cada alianza.

De cada tributo se conoce:

-   Identificador.
-   Nombre.
-   Distrito.
-   Nivel de habilidad.
-   Estado: activo o eliminado.

Implementar una lista doblemente enlazada para representar una alianza.

Desarrollar las siguientes operaciones:

a.  Incorporar un tributo al final de la alianza.\
b.  Incorporar un tributo al principio de la alianza.\
c.  Eliminar un integrante por su identificador.\
d.  Mostrar los integrantes desde el primero hasta el último.\
e.  Mostrar los integrantes desde el último hasta el primero.\
f.  Buscar el integrante con mayor nivel de habilidad.

**Consideraciones:** cada nodo debe contar con referencias al nodo
anterior y al siguiente. Mantener correctamente los enlaces en las
inserciones y eliminaciones, incluyendo los extremos de la lista.

------------------------------------------------------------------------

# Ejercicio 6 -- El control de acontecimientos

**Estructura: Cola circular**

Los Vigilantes del Capitolio registran los acontecimientos que ocurren
en diferentes sectores de la arena. Para evitar que el sistema consuma
memoria innecesariamente, se decide utilizar una cola circular de
capacidad fija.

Cada acontecimiento contiene:

-   Código.
-   Sector de la arena.
-   Descripción.
-   Nivel de riesgo (1 a 5).

Implementar una cola circular mediante una lista enlazada circular. Mantener referencias al frente y al final, de modo que el enlace siguiente del último nodo apunte al frente.

Desarrollar las siguientes operaciones:

a.  Registrar un nuevo acontecimiento. Si la cola está llena, informar
    que no es posible incorporarlo.\
b.  Procesar el acontecimiento más antiguo.\
c.  Consultar el próximo acontecimiento sin quitarlo.\
d.  Mostrar todos los acontecimientos pendientes respetando su orden de
    llegada.\
e.  Informar cuántos acontecimientos tienen nivel de riesgo igual o
    superior a 4.

**Consideraciones:** utilizar índices para representar el frente y la
posición de inserción. Resolver correctamente el avance circular
mediante el operador módulo. No desplazar todos los elementos del
arreglo para simular el comportamiento de una cola.

------------------------------------------------------------------------

# Ejercicio 7 -- El mapa de la arena

**Estructura: Árbol binario de búsqueda**

Los organizadores necesitan consultar rápidamente los sectores de la
arena. Cada sector posee un código numérico único y se almacena en un
árbol binario de búsqueda.

De cada sector se conoce:

-   Código.
-   Nombre.
-   Tipo de terreno.
-   Nivel de peligrosidad.

Implementar un árbol binario de búsqueda ordenado por código de sector.

Desarrollar las siguientes operaciones:

a.  Insertar un nuevo sector, manteniendo la propiedad del árbol binario
    de búsqueda.\
b.  Buscar un sector por su código.\
c.  Mostrar los códigos de los sectores mediante un recorrido inorden.\
d.  Mostrar los códigos mediante un recorrido preorden.\
e.  Calcular la cantidad de nodos hoja del árbol.\
f.  Informar el sector con el código mínimo y el sector con el código
    máximo.

**Consideraciones:** implementar los nodos y los enlaces izquierdo y
derecho. No utilizar estructuras de árboles provistas por bibliotecas
externas.

------------------------------------------------------------------------

# Ejercicio 8 -- El archivo histórico de los Juegos

**Estructura: Archivos**

El Capitolio conserva información de todas las ediciones de los Juegos
del Hambre. Se dispone de un archivo de texto llamado `juegos.txt`,
donde cada registro contiene los siguientes campos separados por punto y
coma:

`edicion;anio;distrito_ganador;nombre_ganador;duracion_dias`

Ejemplo de contenido:

``` text
1;1;2;Tributo_Distrito_2;18
2;2;4;Tributo_Distrito_4;21
3;3;11;Tributo_Distrito_11;16
4;4;12;Tributo_Distrito_12;23
5;5;7;Tributo_Distrito_7;19
```

Desarrollar un programa que permita:

a.  Leer el archivo y mostrar todas las ediciones registradas.\
b.  Informar qué tributo ganó la edición que tuvo mayor duración.\
c.  Calcular cuántas ediciones fueron ganadas por tributos de un
    distrito ingresado por teclado.\
d.  Generar un archivo llamado `ganadores.txt` que contenga únicamente
    los registros de las ediciones ganadas por tributos del Distrito
    12.\
e.  Mostrar el promedio de duración de todas las ediciones registradas.

**Consideraciones:** realizar la lectura y escritura de archivos
utilizando las herramientas de Python. Contemplar el caso de archivo
inexistente o vacío y validar los datos leídos.

------------------------------------------------------------------------

# Ejercicio 9 -- La red de comunicación de los rebeldes

**Estructura: Grafo**

La rebelión contra el Capitolio comienza a extenderse. Los distintos
distritos necesitan establecer canales de comunicación para intercambiar
información.

Representar los distritos como vértices de un grafo y las conexiones de
comunicación como aristas. Cada conexión posee un costo asociado, que
representa el tiempo estimado de transmisión de un mensaje.

Implementar el grafo mediante listas de adyacencia.

Desarrollar las siguientes operaciones:

a.  Agregar un distrito al grafo.\
b.  Establecer una conexión entre dos distritos, indicando su costo.\
c.  Mostrar todos los distritos conectados directamente con un distrito
    determinado.\
d.  Verificar si existe una conexión directa entre dos distritos.\
e.  Implementar un recorrido en profundidad (DFS) a partir de un
    distrito recibido como parámetro, evitando visitar un mismo distrito
    más de una vez.\
f.  Informar cuántos distritos pueden alcanzarse desde un distrito de
    origen.

**Consideraciones:** implementar el grafo utilizando las estructuras de
datos vistas en la materia. El recorrido debe contemplar grafos
desconectados y controlar los vértices ya visitados.

------------------------------------------------------------------------

# Ejercicio 10 -- La estrategia final

**Estructuras integradas: Lista, pila y cola**

Llegó el momento decisivo de los Juegos. El sistema debe administrar los
tributos que continúan activos, los acontecimientos que se producen en
la arena y el historial de eliminaciones.

Se solicita desarrollar un módulo que integre las siguientes
estructuras:

-   Una lista simplemente enlazada con los tributos activos.
-   Una cola con los acontecimientos pendientes de procesar.
-   Una pila con el historial de tributos eliminados.

De cada tributo se conoce:

-   Identificador.
-   Nombre.
-   Distrito.
-   Puntaje de supervivencia.

De cada acontecimiento se conoce:

-   Código.
-   Identificador del tributo afectado.
-   Descripción.
-   Tipo de acontecimiento.

Desarrollar las siguientes operaciones:

a.  Registrar un tributo activo en la lista.\
b.  Encolar un acontecimiento ocurrido en la arena.\
c.  Procesar el próximo acontecimiento de la cola. Si el acontecimiento
    implica la eliminación de un tributo, quitarlo de la lista de
    activos y apilarlo en el historial de eliminados.\
d.  Mostrar los tributos que continúan activos.\
e.  Mostrar el historial de eliminaciones desde la más reciente hasta la
    más antigua, sin perder información ni alterar la pila original.\
f.  Informar quién es el último tributo activo, si existe uno solo. Si
    quedan varios, informar que los Juegos continúan.

**Consideraciones:**

-   Las tres estructuras deben implementarse manualmente.
-   No se permite reemplazar la lista, la cola o la pila por listas
    nativas de Python.
-   La operación de procesamiento debe mantener la consistencia entre
    las tres estructuras.
-   Contemplar acontecimientos cuyo tributo ya no se encuentre activo y
    colas vacías.

------------------------------------------------------------------------

## Criterios generales de evaluación

  Criterio                                                Puntaje de referencia
  ----------------------------------------------------- -----------------------
  Implementación correcta de la estructura solicitada                  4 puntos
  Resolución de las operaciones requeridas                             3 puntos
  Manejo de casos particulares y validaciones                          2 puntos
  Claridad, organización y legibilidad del código                       1 punto
  **Total por ejercicio**                                         **10 puntos**

## Entrega

El estudiante deberá entregar los archivos `.py` correspondientes a los
ejercicios, respetando la separación solicitada por el docente.

Cada ejercicio deberá incluir las clases necesarias, sus operaciones y
pruebas de funcionamiento.

**Importante:** se evaluará tanto el resultado obtenido como la correcta
implementación de las estructuras de datos. Una solución que produzca el
resultado esperado, pero reemplace la estructura solicitada por otra de
Python, no cumplirá con el requerimiento de implementación.

------------------------------------------------------------------------

**Que la suerte esté siempre de su lado.**
