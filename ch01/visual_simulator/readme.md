# <img src="../resources/figures/robot-removebg.png" width="50" height="50" alt="Robot" /> R4-Finder: Simulador de Algoritmos de IA para Búsqueda Informada y no Informada

**R4-Finder** es un entorno interactivo desarrollado en **Python** y **Pygame** para visualizar, comparar y analizar el comportamiento de algoritmos de búsqueda informada y no informada sobre ambientes representados como laberintos con obstáculos, costos variables y heurísticas Euclideanas y de tipo Manhattan. Este entorno permite abstraer conceptos complejos tales como el de agente, espacio de estados, set de acciones, rutas óptimas, costo acumulado y número de nodos visitados, los cuales convencionalmente se describen mediante árboles de búsqueda o grafos. A continuación se describen los aspectos relacionados con el uso del simulador, su instalación y los conceptos principales involucrados. Para tener mayor información sobre los aspectos teóricos, puede consultar el libro guía en el siguiente enlace:  <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/ch01.pdf">IA-ML-Book.</a>

---

## 📑 Tabla de Contenidos
1. [Manual de Usuario](#-1-manual-de-usuario)
2. [Instalación y Ejecución](#-2-instalación-y-ejecución)
3. [Justificación](#-3-justificación)
4. [Fundamentos Teóricos de los Algoritmos](#-4-fundamentos-teóricos-de-los-algoritmos)
   - 4.1. [Agente](#41-agente)
   - 4.2. [Árbol de Búsqueda](#42-árbol-de-búsqueda)
   - 4.3. [Búsqueda no Informada](#43-búsqueda-no-informada)
     - 4.3.1. [Depth First Search](#431-depth-first-search-dfs) 
     - 4.3.2. [Breadth First Search](#432-breadth-first-search-bfs)
     - 4.3.3. [Uniform Cost Search](#433-uniform-cost-search-ucs)
   - 4.4. [Búsqueda Informada](#44-búsqueda-informada)
     - 4.4.1. [Greedy Best First Search](#441-greedy-best-first-search-gbfs)
     - 4.4.2. [A*](#442-a)
5. [Guía de Laboratorio: Experimentos Sugeridos](#-5-guía-de-laboratorio-experimentos-sugeridos)
6. [Referencias](#-referencias)

---
## ✨ 1. Manual de Usuario

**R-4 Finder** es un entorno interactivo que permite ejecutar algoritmos de búsqueda informada y no informada en un ambiente basado en laberintos por los cuales un agente busca un estado meta a partir de un estado inicial que el usuario puede cambiar a su gusto. Adicionalmente, es posible cambiar el valor del costo de cada acción (transición entre estados), de tal manera que el ambiente varíe y genere nuevas soluciones para el agente. El espacio de estados se representa como un sistema de coordenadas en dos dimensiones, lo que significa que cada estado tiene un valor en **x** y en **y**. De esta manera, es posible que se puedan definir heurísticas de tipo Euclideano y Manhattan desde cada estado hasta la meta (más detalle en la sección [Agente](#41-agente)). Los algoritmos disponibles en R-4 Finder son los siguientes:
* **Búsqueda no informada:** DFS, BFS, UCS.
* **Búsqueda informada:** GBFS (Heurística Euclidiana), GBFS (Heurística Manhattan), A*(Heurística Euclidiana) y A*(Heurística Manhattan).
  
Los detalles teóricos de los algoritmos se describen en la sección [Fundamentos Teóricos de los Algoritmos](#-4-fundamentos-teóricos-de-los-algoritmos).

### :computer: 1.1. Entorno Gráfico
Cuando el simulador se inicia, aparecerá la interfaz mostrada en la Figura 1. 

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_1.png" />
  <br>
  <em>Figura 1: Interfaz inicial. Los estados se representan como círculos verdes. El estado meta se representa con una bandera verde.</em>
</p>

Los estados del espacio de estados se representan como círculos verdes, siendo el estado meta el que tiene una bandera verde. El primer menú desplegable, denominado **Alg.**, permite seleccionar una de las 7 alternativas de búsqueda siguientes:
* **DFS**: Depth First Search.
* **BFS**: Breadth First Search.
* **UCS**: Uniform Cost Search.
* **GBFS-EU**: Greedy Best First Search con heurística Ecuclideana.
* **GBFS-MH**: Greedy Best First Search con heurística Manhattan.
* **A-star-EU**: A-star con con heurística Ecuclideana.
* **A-star-MH**: A-star con con heurística Manhattan.

Una vez el algoritmo sea seleccionado, el simulador calcula la ruta según lo establece la teoría de cada caso (ver sección [Fundamentos Teóricos de los Algoritmos](#-4-fundamentos-teóricos-de-los-algoritmos)) y procede a mostrar el camino a seguir por el agente hasta la meta. La ejecución termina cuando el agente (R4) llega a la meta, pero se puede interrumpir en cualquier momento si se desea ejecutar otro algoritmo del listado.

El menú desplegable denominado **Lab.**, permite seleccionar entre dos laberintos. El primero es uno simple como el mostrado en la Figura 1, y el otro es uno complejo como el de la Figura 2. Este último permite que el usuario haga más variaciones en los costos y los estados iniciales, obteniéndo así, mayores diferencias en el comportamiento de los algoritmos en términos de tiempo de ejecución, rutas óptimas, nodos visitados, etc.

<p align="center">
  <img width="500" alt="Interfaz" src="../resources/figures/interfaz_2.png" />
  <br>
  <em>Figura 2: Laberinto complejo. Permite obtener mayores variaciones en las métricas de comparación entre algoritmos.</em>
</p>

Mientras el agente se desplaza por el laberinto según la ruta que cada algorimo planea, es posible cambiar la velocidad de movimiento con el botón denominado **Vel.**. 
Por otra parte, el usuario podrá ver los resultados de cada ejecución en la interfaz de resultados, a la cual se accede mediante el botón **Ver Resultados**. Esta interfaz luce como se muestra en la Figura 3. En esta se pueden hacer comparaciones entre los algoritmos en términos de tiempos de ejecución, número de nodos expandidos y costo para llegar a la meta.

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_res.png" />
  <br>
  <em>Figura 3: Interfaz de resultados.</em>
</p>

Cada algoritmo mostrado en la primera columna de la Tabla de resultados, tiene un enlace a su información teórica, en donde el usuario puede reforzar conceptos mientras interactúa con el simulador. Así, por ejemplo, si se da click en el enlace del algorimo DFS, se abrirá una ventana como la de la Figura 4.

<p align="center">
  <img width="500" alt="Interfaz" src="../resources/figures/interfaz_concepts.png" />
  <br>
  <em>Figura 4: Interfaz para acceder a conceptos de cada algoritmo.</em>
</p>

### :moneybag: 1.2. Modificación de Costos
Cuando se seleccionan algoritmos basados en costos, tales como UCS y A*, en la interfaz aparecerán encerrados dentro de estrellas de color amarillo, los valores de las transiciones entre estados (valores de las acciones), tal como se muestra en la Figura 5. 

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_costos_1.png" />
  <br>
  <em>Figura 5: Ambiente con costos entre estados.</em>
</p>

Inicialmente, estos costos se cargan con valores por defecto, sin embargo, es posible cambiarlos haciéndo **click derecho** sobre el valor contenido dentro de la estrella cuyo costo se desea modificar (ver Figura 6). Es importante tener en cuenta que estos valores deben ser mayores que cero, tal como se establece en la teoría que rige a estos algoritmos. Una vez puesto en el nuevo valor en el campo de texto emergente y aceptado el cambio, el costo se modificará dentro del ambiente del agente. Estos cambios en los costos permiten que el usuario pueda analizar la forma en la que actúan los algoritmos ante transformaciones del ambiente, identificándo variaciones en el número de nodos expandidos, tiempos de ejecución, costos, etc.

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_costos_2.png" />
  <br>
  <em>Figura 6: Interfaz para cambio de valores de costos de las acciones.</em>
</p>

### :house: 1.3. Modificación de Estado Inicial
Para cualquiera de los algoritmos, es posible cambiar el estado inicial del agente. Para ello, se debe hacer **click izquierdo** en el estado (círculo verde) al que se quiere llevar al agente. Este cambio se puede hacer en cualquier momento, incluso cuando se esté ejecutando un algoritmo. Tal como ocurre para los cambios en los costos, los cambios de nodo inicial permiten transformar el ambiente del agente y así encontrar variaciones interesantes en las métricas de los algoritmos, tales como nodos expandidos, tiempos de ejecución, etc.

### :monorail: 1.4. Señalización de Ruta e Identificación de Nodos Expandidos.
Una vez se selecciona un algoritmo, los estados que se expanden (visitan) en cada caso, se marcan con un círculo negro sin relleno. Estos círculos con línea exterior negra solamente indican cuantos estados tuvo que analizar cada algoritmo antes de encontrar la ruta a la meta, sin que esto signifique que el agente debe pasar por cada uno de ellos para cubrir su ruta desde el estado inicial al estado meta. Los nodos que realmente hacen parte del camino hacia la meta son aquellos intersectados por la línea verde transparente que es seguida por el agente. Estos aspectos se ilustran en la figura 7.

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_ruta.png" />
  <br>
  <em>Figura 7: Nodos expandidos (nodos en verde con línea exterior negra) y nodos dentro de la ruta hacia la meta (línea verde transparente).</em>
</p>

### :trumpet: 1.5. Algoritmos Basados en Heurísticas.
Para los algoritmos basados en heurísticas, tales como GBFS y A*, la interfaz mostrará a los nodos en formato rectangular, conteniendo dentro de estos el valor calculado mediante el método Euclideano o Manhattan, según el caso. Los rectángulos verdes representan los nodos que no han sido expandidos por el algoritmo, mientras que los rectángulos negros representan los nodos que si lo fueron. De igual manera, la ruta definitiva que seguirá el agente, la cual fue calculada por el algoritmo, se marca con una línea verde transparente. Estos aspectos se muestran en la Figura 8 para el caso específico de A*. El caso de GBFS es similar, exceptuando los valores de costos.

<p align="center">
  <img width="380" alt="Interfaz" src="../resources/figures/interfaz_heu.png" />
  <br>
  <em>Figura 8: Aspecto para nodos expandidos y no expandidos para algoritmos basados en heurísticas.</em>
</p>

---
## 🚀 2. Instalación y Ejecución

### 2.1. Requisitos previos
* Python 3.11 o superior.

### 2.2. Pasos
#### 2.2.1. Windows: 
   - Descargue aquí 👉 [R4-Finder-Windows.zip](https://github.com/daalmart/IA-ML-Book/releases/download/v1.0.0/R4-Finder-Windows.zip). Descomprímalo y ejecute el archivo **R4-Finder.exe**.
#### 2.2.2. En linux: 
   - Descargue el código fuente aquí 👉 [R4-Finder-Source-Code.zip](https://github.com/daalmart/IA-ML-Book/releases/download/src-v1.0.0/source_code.zip).
   - Descomprímalo y dentro de la carpeta **source_code** abra un **Terminal**. 
   - Dé permisos de ejecución al archivo ``ejecutar.sh`` mediante el siguiente comando: ``chmod +x ejecutar.sh``.
   - Ejecutar el siguiente comando: ``./ejecutar.sh``.         

#### 2.2.3. Mediante descarga con Git
   ##### Paso1: Descargar únicamente el código del simulador (con Git)

   Abra una terminal y ejecute estos comandos en orden para clonar **solo la subcarpeta del simulador** (sin descargar el resto del repositorio):
   
   ```bash
   git clone --filter=blob:none --no-checkout [https://github.com/daalmart/IA-ML-Book.git](https://github.com/daalmart/IA-ML-Book.git)
   cd IA-ML-Book
   git sparse-checkout set ch01/visual_simulator/source_code
   git checkout main
   cd ch01/visual_simulator/source_code
   ```
   
   ##### Paso 2: Instalar dependencias y ejecutar
   
   Con la terminal ubicada dentro de `source_code`, cree un ambiente, instale las librerías necesarias e inicie el simulador:
   
   ```bash
   echo "Creando entorno virtual..."
   python3 -m venv venv
   
   echo "Activando entorno virtual..."
   source venv/bin/activate
   
   echo "Instalando dependencias..."
   python -m pip install --upgrade pip
   pip install pygame-ce numpy pyinstaller
   pip install pygame-menu --no-deps
   pip install pyperclip typing-extensions
   
   
   echo "Iniciando el simulador..."
   python3 run.py
   ```
   

---
## 🔎 3. Justificación
Los algoritmos de búsqueda son uno de los pilares de la inteligencia artificial y constituyen uno de los elementos con mayor aplicación en sistemas de navegación (Google Maps y Waze), sistemas de logística de transporte [1][2], robótica y vehículos autónomos [3],[4], enrutamiento de paquetes en redes de telecomunicaciones[5], entre otras. El aprendizaje de estos algoritmos se ha enfocado convencionalmente a la comprensión de la estructura de las pilas y colas que se emplean en cada caso, así como también en la representación algorítmica de cada uno de ellos [6]. Convencionalmente, el estudio de sus principales características tales como el espacio de estados, el set de acciones, los costos y las heurísticas, se representa a través de grafos o árboles de búsqueda, dificultando la comprensión de la teoría de cada algoritmo, especialmente en estudiantes con poca formación en informática. Adicionalmente, los mecanismos que se usan para mejorar el entendimiento de estos conceptos se basan en ambientes estáticos, en los que los costos de las acciones o los estados iniciales son siempre los mismos, disminuyendo enormemente la capacidad de identificar variaciones en los tiempos de ejecución, variaciones de rutas óptimas y el comportamiento bajo heurísticas admisibles, no admisibles, consistentes y no consistentes. En ese sentido, este simulador busca mejorar la comprensión de cada concepto, permitiendo que, desde un entorno gráfico e interactivo, el usuario pueda abstraer elementos tales como el de agente por medio de un vehículo autónomo, el concepto de espacio de estados representado por ubicaciones en un espacio en 2D, el set de acciones por medio de las posibilidades de movimiento en cada ubicación y el de ambiente, representado por múltiples laberintos con abismos, ríos de lava y puentes que generan cambios en los costos de las acciones. Además, el usuario tiene la posibilidad de cambiar el estado inicial del agente, generando un ambiente diferente bajo el cual las condiciones de búsqueda del estado meta varían, permitiéndo que se hagan comparaciones de desempeño en términos de nodos visitados, tiempos de ejecución y rutas hacia la meta. También es posible cambiar los valores de costo entre acciones, con lo cual el usuario podrá identificar como actúan los algoritmos basados en costos en la selección de rutas óptimas, aspecto que, sumado a la capacidad de elegir entre heurísticas Euclideana y Manhattan, permite que se generen soluciones óptimas y sub-óptimas en casos como el algoritmo A*.  

---
## 🧠 4. Fundamentos Teóricos de los Algoritmos
Los algoritmos de búsqueda son pilares fundamentales de la inteligencia artificial y han sido ampliamente utilizados para resolver problemas en los que a partir de un estado inicial se requiere llegar a un estado meta. Dentro de las aplicaciones de estos algoritmos se pueden encontrar soluciones para planificación de rutas y navegación geográfica (Google Maps), navegación en vehículos autónomos, pathfinding en video juegos, optimización de rutas en cadenas de suministro y enrutamiento de paquetes en redes de comunicaciones, entre muchas otras más. A continuación se describen los principales conceptos relacionados con los algoritmos de búsqueda informada y no informada, con el fin de dar soporte al simulador desarrollado. Para obtener información más detallada, se puede dirigir al libro del curso de introducción a la inteligencia artificial, disponible en: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/ch01.pdf">Capítulo 1.</a>

### 4.1. Agente
Un agente representa a una entidad con capacidad computacional que advierte los cambios en el ambiente mediante sensores y actúa de acuerdo con el conjunto de acciones disponible, hasta alcanzar el objetivo. Un agente puede representar a múltiples entidades dentro del contexto de la inteligencia artificial. Puede ser un vehículo autónomo, el cual puede decidir sobre sus acciones dependiendo de las variaciones del tráfico; un generador fotovoltaico o eólico que toma decisiones de acuerdo a los niveles de energía disponible en las baterías, la radiación solar o intensidad de los vientos y la demanda de energía; un vehículo aéreo no tripulado usado para agricultura de precisión en riego o fumigación de cultivos que decide sobre los niveles de agua o pesticida que debe aplicar dependiendo de la resequedad de la planta o nivel de plaga, respectivamente; un dron usado para actividades de búsqueda y rescate que identifica posibles víctimas a través de objetos tales como ropa, zapatos u otros elementos que sugieren la presencia de personas; un software de asistencia personal que agenda citas o automatiza actividades recurrentes.
Un agente opera dentro de un ambiente, y que ese ambiente posee múltiples estados que conforman lo que conocemos como espacio de estados. Dentro de cada estado, el agente puede tomar decisiones, es decir, ejecutar acciones que pertenecen al set de acciones. Esto se ilustra mejor en la Figura 1.

<p align="center">
  <img width="300" height="300" alt="R4_1" src="../resources/figures/R4_1.png" />
  <br>
  <em>Figura 1: Un agente (vehículo) dentro de un ambiente con un espacio de estados y un set de acciones (arriba, abajo, derecha e izquierda). En este caso, el espacio de estados está dado por posiciones que el vehículo puede ocupar en su ruta desde el estado inicial hacia el el estado meta (bandera verde).</em>
</p>
Un agente puede calcular el conjunto de estados por los que debe pasar para llegar a la meta bajo diferentes condiciones que inluyen transiciones entre estados a través de acciones, costos de las acciones, valores de heurística y combinaciones de estos dos últimos parámetros. Para ello utiliza algoritmos de búsqueda informada y no informada. La búsqueda no informada involucra el conocimiento del estado inicial y el estado meta, junto con costos de las acciones. Dentro de estos algoritmos tenemos DFS (Depth First Search), BFS (Breadth First Search) y UCS (Uniform Cost Search) también denominado Dijkstra en honor al matemático y científico de la computación neerlandés Edsger W. Dijkstra. Por otra parte, los algoritmos de búsqueda informada usan valores de heurística para proporcionar cierta información sobre la ruta que el agente debe seguir con el fin de llegar a la meta con un costo menor. Dentro de este tipo de algoritmos tenemos GBFS (Greedy Best First Search) y A*, el primero basado completamente en heurísticas, y el segundo basado en la combinación de estos valores y el costo entre acciones. En el caso del simulador mostrado en esta sección, los valores de heurística siguen dos aproximaciones sobre los que el usuario puede escoger. La primera es una heurística Euclideana calculada desde cada estado hasta el estado meta usando la siguiente expresión:

$$h_{\text{euclidiana}}(n) = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}.$$

La segunda se calcula también desde cada estado hasta el estado meta usando una distancia Mahnattan por medio de la siguiente expresión:

$$h_{\text{manhattan}}(n) = |x_1 - x_2| + |y_1 - y_2|,$$

donde $x_i$, $y_i$ representan las posiciones en el plano 2D para el agente mostrado en la Figura 1.

### 4.2 Árbol de Búsqueda
Un árbol de búsqueda es un mecanismo gráfico que permite representar al espacio de estados mediante nodos (círculos) y las transiciones entre estos (enlaces entre nodos) que se producen por las acciones. En algunos casos, los enlaces entre nodos pueden incluir valores que reflejan los costos o recompensas por pasar de un estado a otro. En la Figura 2a, se muestra un ambiente en el que un agente tiene tres posibles rutas que parten de un estado inicial descrito por el círculo número uno. Cada círculo representa un estado del espacio de estados y puede interpretarse como una ubicación en un plano 2D con coordenadas (x,y). El agente puede moverse hacia los estados ejecutando las acciones representadas por las flechas. Es decir, tiene el siguiente set de acciones {adelante, atrás, izquierda y derecha}, pero algunas de estas no están disponibles en ciertos estados. La Figura 2b muestra la representación de este escenario a través de un árbol de búsqueda con un estado inicial o raíz dado por el círculo 1, un estado final o meta dado por el círculo 5, estados intermedios y acciones, las cuales son representadas como enlaces que conectan a los nodos para indicar las transiciones posibles entre estos. Algunos estados pueden aparecer más de una vez cuando hay varias transiciones que conducen a ellos, tal como ocurre con el estado meta y el estado 8. Es importante resaltar que generalmente en un árbol de búsqueda los enlaces no se simbolizan como flechas, lo cual indica que hay bi-direccionalidad entre estados. Esto significa que, dependiendo del problema, devolvernos de un estado X a un estado Y pueda requerir una acción no necesariamente contraria a la que produjo la transición entre Y y X.

<div align="center">
  <table>
    <tr>
      <td align="center">
        <img width="300" alt="Escenario real." src="../resources/figures/searchTree.png" />
        <br />
        <sub><b>a) Escenario real.</b> Un agente con tres rutas diferentes. Algunas lo pueden llevar hasta la meta pero otras pueden ser fatales. El agente puede moverse a través de las ubicaciones dentro del laberinto, las cuales están representadas por círculos numerados. En este caso, tales ubicaciones representan los estados. La dirección de las flechas indica la acción que el agente puede usar en cada estado.</sub>
      </td>
      <td align="center">
        <img width="300" alt="Árbol de búsqueda." src="../resources/figures/search_tree_tikz.png" />
        <br />
        <sub><b>b) Árbol de búsqueda.</b> Algunos estados pueden aparecer más de una vez debido a que secuencias diferentes pueden conducir a ellos. En este caso tenemos dos rutas hacia el estado meta (Goal) y dos rutas diferentes para llegar al abismo con lava (estado 8).</sub>
      </td>
    </tr>
  </table>
  <p><em>Figura 2: Ejemplo de ambiente para un agente o vehículo autónomo (a), y su representación como un árbol de búsqueda (b).</em></p>
</div>

## 4.3. Búsqueda no Informada
La búsqueda no informada es aquella en la que el agente no tiene ninguna noción sobre el costo o la distancia para llegar a la meta; en otras palabras, carece de toda heurística que le proporcione alguna idea de hacia dónde dirigirse. Sin embargo, conoce el estado inicial, el conjunto de acciones aplicables en cada estado, los costos de cada acción y el estado meta. Los algoritmos de búsqueda no informada implementados en nuestro simulador son Depth First Search (DFS), Breadth First Search (BFS) y Uniform Cost Search (UCS). 

### 4.3.1. Depth First Search (DFS)
Es un algoritmo que hace una revisión de nodos hacia lo profundo de las ramas del árbol de búsqueda. Utiliza como mecanismo una pila tipo LIFO, en la cual inserta los nodos que se evalúan para identificar si son o no el nodo meta. Adicionalmente, cada nodo que ingresa a la pila  se marca como visitado para evitar ciclos infinitos. Cuando el nodo evaluado no es el nodo meta, se insertan en la pila sus nodos hijos y se repite el proceso hasta llegar a la solución. Si un nodo no tiene hijos, y además no es el nodo meta, el algoritmo genera un proceso de retroceso (backtracking) para seguir la búsqueda en el siguiente nodo disponible. Para entender mejor este proceso, suponga el caso del árbol de decisión mostrado en la Figura 3. 

<p align="center">
  <img width="300" alt="Visitados DFS" src="../resources/figures/treeCh01.png" />
   <br>
  <em>Figura 3: Árbol de búsqueda con nodo inicial A y nodo meta D. Las acciones están dadas por las letras en minúscula. Las acciones asociadas a backtracking se muestran como letras acompañadas de comilla simple (apóstrofo) y en color rojo.</em>
</p>

Los pasos a seguir por el algoritmo son los siguientes:

1. Se inserta el nodo inicial en la pila LIFO: [A].
2. Se extrae A de la pila y se marca como nodo visitado. Ya que el nodo A no es la meta, insertamos sus hijos en la pila y se marcan como visitados. La pila ahora es [B, C]. Es común que en las implementaciones en lenguajes de programación se denomine como pop y push a los procesos de extracción e inserción en la pila, respectivamente.
3. Si tenemos en cuenta que los nodos en la pila se van insertando de izquierda a derecha, entonces el nodo C es el último que entró. Por lo tanto, extraemos C. Ya que C no es el nodo meta, extraemos su único hijo que en este caso es F, lo ponemos en la pila y lo marcamos como visitado. La pila resultante es [B, F].
4. El siguiente nodo en ser extraído es el último en entrar (pila LIFO). Entonces extraemos F. Ya que no es el nodo meta, y no tiene hijos, se pasa a extraer el nodo B. Como se puede apreciar, en este paso hubo backtracking o retroceso, el cual no requirió manejo adicional debido a que está implícito en la forma en la que trabaja la pila LIFO.
5. Dado que el nodo B ya fue marcado como visitado, no se vuelve a insertar en la pila. El proceso de marcar a los nodos como visitados es muy importante cuando hay múltiples caminos al mismo nodo, esto evitará que el algoritmo se quede en un bucle infinito.
6. Se extrae el nodo B. Al no ser la meta, sus hijos, se marcan como visitados y se se extraen ponen en la pila, con lo cual se tiene [D, E].
7. E sale de la pila y se genera backtracking debido a que no tiene hijos y tampoco es la meta.
8. Solamente queda el nodo D. Dado que este es la meta, el algoritmo termina. La secuencia final de estados visitados es:

<p align="center">
  <img width="500" height="100" alt="Visitados DFS" src="../resources/figures/visitadosDFS.png" />
</p>

y las acciones que el agente debe ejecutar son {b,e,e’,b’,a,d,d’,c}. Los nodos que se muestran en gris y con línea punteada, son aquellos que ya se habían marcado como visitados y no ingresan a la pila LIFO por segunda vez, esto, tal como ya lo hemos dicho, con el fin de evitar bucles infinitos en el algoritmo.

La implementación computacional de DFS usada en nuestro simulador, está disponible en el siguiente enlace: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/uninformed_search/dfs_bfs.ipynb">DFS.</a> En el enlace también encontrará ejemplos de uso para resolver problemas planteados como árboles de búsqueda.

### 4.3.2. Breadth First Search (BFS)
A diferencia del DFS, el algoritmo BFS hace una búsqueda del nodo meta hacia lo ancho del árbol. Para lograr esto, BFS se vale de una cola tipo FIFO, en la cual, el primer nodo en entrar es el primero en salir. En otras palabras, el comportamiento implícito en el proceso de inserción y extracción de este tipo de cola, garantiza que el árbol sea explorado hacia lo ancho y no hacia lo profundo como ocurre con DFS y su pila tipo LIFO. Para describir con mayor detalle el proceso, vamos a utilizar nuevamente el árbol mostrado en la Figura 3. Los pasos que el algoritmo sigue son los siguientes:
1. Se inserta el nodo inicial en la cola FIFO: [A].
2. Se extrae A de la cola y se marca como nodo visitado. Ya que el nodo A no es la meta, insertamos sus hijos en la cola y se marcan como visitados. La cola ahora es [B, C].
3. Si tenemos en cuenta que los nodos en la cola se van insertando de izquierda a derecha, entonces el nodo B fue el primero en entrar, por lo tanto, extraemos B. Ya que B no es el nodo meta, extraemos sus hijos, los ponemos en la cola y los marcamos como visitados. La pila resultante es [C, D, E].
4. El siguiente nodo en ser extraído es C, dado que ingresó antes que los nodos D y E. Ya que no es el nodo meta, extraemos su único hijo que es el nodo F, y lo ponemos en la cola, cuyo contenido ahora es [D, E, F].
5. Se extrae el nodo D. Dado que este es la meta, el algoritmo termina. La secuencia final de estados visitados es:

<p align="center">
  <img width="500" height="100" alt="Visitados BFS" src="../resources/figures/visitadosBFS.png" />
</p>

y las acciones que el agente debe ejecutar son {a,a’,b,b’,a,c}. Los nodos que se muestran en gris y con línea punteada, son aquellos que ya se habían marcado como visitados y no ingresan a la cola FIFO por segunda vez, esto, tal como ya lo hemos dicho, con el fin de evitar bucles infinitos en el algoritmo. Es importante tener en cuenta que en BFS no hay proceso de backtracking debido a que el algoritmo no se devuelve hacia los nodos padre. Si comparamos el número de nodos visitados en DFS y BFS, nos damos cuenta que BFS solamente visitó 3 nodos antes de llegar a la meta; por el contrario, DFS visitó 5, lo que supone que DFS toma más tiempo de ejecución para el caso de nuestro ejemplo. En términos de acciones ejecutadas, se puede apreciar que en BFS se tuvieron 6, 2 menos que en DFS.

### 4.3.3. Uniform Cost Search (UCS)
El algoritmo UCS, también conocido como búsqueda de costo uniforme, se basa en el mismo principio que el algoritmo de Dijkstra, propuesto por el matemático y científico
de la computación neerlandés Edsger W. Dijkstra, para encontrar caminos de costo mínimo desde un nodo de origen, considerando costos de transición no negativos. UCS utiliza una cola de prioridad en la cual los nodos con menor costo acumulado, es decir, los nodos cuya suma de costos de acciones en dirección al nodo inicial sea mínima, son los primeros en ser extraídos. De esta manera, a partir del nodo inicial, el algoritmo va almacenando en la cola de prioridad los nodos junto con sus respectivos costos acumulados, y selecciona para expansión aquel cuyo costo acumulado sea menor. Este proceso continúa hasta que el nodo meta es seleccionado para su expansión, es decir, hasta que es extraído de la cola. Para ilustrar este proceso, considere el ejemplo de la Figura 4, el cual representa una situación que podría enfrentar un vehículo autónomo cuyo objetivo es llegar desde la cuidad de Bogotá, al Valle de Sibundoy, en Colombia, utilizando dos rutas diferentes: una a través del departamento del Huila pasando por la ciudad
de Neiva y otra atravesando el departamento del Cauca, pasando por la ciudad de Popayán. Los pasos que el algoritmo ejecuta se muestran en la Tabla 1. Observe que la ruta que escogería el vehículo autónomo utilizando UCS es la que atraviesa el departamento del Cauca, dado que el costo acumulado de esta ruta es 29, mientras que la otra ruta acumula un costo de 30. Aunque este resultado puede parecer bastante obvio para un ser humano, es importante recordar que los algoritmos de inteligencia artificial, como los expuestos en este libro, constituyen herramientas que permiten dotar a los sistemas computacionales de mecanismos para analizar diferentes alternativas y seleccionar aquella que, de acuerdo con los criterios establecidos, resulte más conveniente.

<p align="center">
  <img width="300" alt="UCS" src="../resources/figures/UCS.png" />
   <br>
  <em>Figura 4: Árbol de búsqueda que representa el viaje de un vehículo autónomo desde Bogotá hasta el Valle de Sibundoy en Colombia. Los costos entre estados (nodos del árbol) se estiman a partir del estado histórico de las vías.</em>
</p>

<div align="center">

| Paso | Nodo que se extrae | Nodo que ingresa – costo acumulado | Estado de la cola |
| :---: | :--- | :--- | :--- |
| 1 | – | Bogotá – 0 | `[(Bogotá, 0)]` |
| 2 | Bogotá | Melgar – 4, Girardot – 5 | `[(Melgar, 4), (Girardot, 5)]` |
| 3 | Melgar | Ibagué – 6 | `[(Girardot, 5), (Ibagué, 6)]` |
| 4 | Girardot | El Espinal – 7 | `[(Ibagué, 6), (El Espinal, 7)]` |
| 5 | Ibagué | Armenia – 13 | `[(El Espinal, 7), (Armenia, 13)]` |
| 6 | El Espinal | Neiva – 10 | `[(Neiva, 10), (Armenia, 13)]` |
| 7 | Neiva | Pitalito – 14 | `[(Armenia, 13), (Pitalito, 14)]` |
| 8 | Armenia | Cali – 15 | `[(Pitalito, 14), (Cali, 15)]` |
| 9 | Pitalito | Mocoa – 20 | `[(Cali, 15), (Mocoa, 20)]` |
| 10 | Cali | Popayán – 19 | `[(Popayán, 19), (Mocoa, 20)]` |
| 11 | Popayán | Pasto – 26 | `[(Mocoa, 20), (Pasto, 26)]` |
| 12 | Mocoa | Valle de Sibundoy – 30 | `[(Pasto, 26), (Valle de Sibundoy, 30)]` |
| 13 | Pasto | Valle de Sibundoy – 29 | `[(Valle de Sibundoy, 29), (Valle de Sibundoy, 30)]` |
| 14 | Valle de Sibundoy | – | `[(Valle de Sibundoy, 30)]` |

<p align="center"><em>Tabla 1: Evolución de la cola de prioridad durante la ejecución de UCS para el árbol de la Figura 4.</em></p>
</div>

La implementación computacional de UCS usada en nuestro simulador, está disponible en el siguiente enlace: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/uninformed_search/ucs.ipynb">UCS.</a> En el enlace también encontrará ejemplos de uso para resolver problemas planteados como árboles de búsqueda.

---
## 4.4. Búsqueda Informada
En la búsqueda informada, el agente dispone de información adicional sobre el problema que puede utilizar para orientar la exploración hacia aquellos estados que parecen
más prometedores. De esta manera, es posible reducir el número de estados explorados y, en determinadas condiciones, encontrar una solución con menor esfuerzo computacional. Los algoritmos de búsqueda informada implementados en nuestro simulador son Greedy Best First Search (GBFS) y A*, los cuales se soportan en valores de heurísticas y costos acumulados. 

### 4.4.1. Greedy Best First Search (GBFS)
El algoritmo Greedy Best-First Search, orienta la exploración utilizando exclusivamente los valores proporcionados por la función heurística h(n), sin considerar el costo de las acciones. Para ello, emplea una cola de prioridad en la que los nodos se organizan de acuerdo con su valor heurístico, de tal manera que se selecciona para expansión, el nodo con el menor valor de h(n), bajo la interpretación de que este valor da un indicio del mejor camino hacia la meta. De esta manera, el algoritmo prioriza aquellos nodos que, de acuerdo con la información heurística disponible, parecen estar más cerca de conducir hacia la solución. En el caso expuesto en la Figura 5, desde el estado inicial, el orden de prioridad para exploración es 2,6 y 9, es decir, que el agente seguirá el camino en dirección hacia el nodo 2. Todos los pasos que seguirá el algoritmo GBFS para este ejemplo se muestran en la Tabla 2.

<p align="center">
  <img width="300" alt="GBFS" src="../resources/figures/heuristic.png" />
   <br>
  <em>Figura 5: Caso del espacio de estados para un vehículo autónomo que busca llegar a la meta. Para cada nodo n, se define una heurística h(n) que disminuye para aquellos nodos que tienen mejor potencial para conducir hacia la meta. El agente preferirá irse por la ruta del nodo 2.</em>
</p>

<div align="center">
   
| Paso | Nodo que entra | $h(n)$ | Nodo que sale |
| :---: | :--- | :--- | :---: |
| 1 | 1 | $h(1) = 4$ | – |
| 2 | 2, 6, 9 | $h(2) = 3$, $h(6) = 4$, $h(9) = 30$ | 1 |
| 3 | 3 | $h(3) = 2$ | 2 |
| 4 | 4 | $h(4) = 1$ | 3 |
| 5 | 5 | $h(5) = 0$ | 4 |
| 6 | – | – | 5 |

<p align="center"><em>Tabla 2: Ejecución de Greedy Best-First Search para el ejemplo de la Figura 5. GBFS no considera costos acumulados sino solamente valores de heurística.</em></p>

</div>

Tal como ya lo mencionamos en la sección [Agente](#agente), la función heurística h(n) en el caso de nuestro simulador ofrece dos opciones, una heurística Euclideana y otra de tipo Manhattan, ambas considerando las coordenadas x e y de cada uno de los nodos para calcular las distancias hasta el nodo meta.

La implementación computacional de GBFS usada en nuestro simulador, está disponible en el siguiente enlace: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/informed_search/gbfs.ipynb">GBFS.</a> En el enlace también encontrará ejemplos de uso para resolver problemas planteados como árboles de búsqueda.

### 4.4.2. A*
El algoritmo de búsqueda A* combina las cualidades de UCS y GBFS, dado que utiliza una cola de prioridad que considera tanto el costo acumulado de las acciones como los valores de la heurística. Desde un punto de vista más formal, si denominamos f(n) a la función de costo total utilizada por A*, g(n) a la función de costo acumulado usada en UCS y h(n) a la función heurística analizada para GBFS, se tiene que

f (n) = g(n) + h(n),

es decir, A* considera el costo acumulado de cada nodo desde el nodo inicial hasta n, representado por g(n), y una estimación del costo restante desde n hasta la meta, representada por h(n). De esta manera, el algoritmo busca un equilibrio entre el costo que ya se ha tenido que asumir para llegar a un determinado nodo y el costo estimado que aún falta para alcanzar la meta. Bajo condiciones apropiadas sobre la función heurística, tales como la admisibilidad y la consistencia, este comportamiento permite que A* sea completo y encuentre soluciones óptimas. Estas condiciones se describen a continuación de manera resumida. Para obtener más detalles sobre estos concpetos, remítase al Capítulo 1 del libro de introducción a la inteligencia artificial, disponible en: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/ch01.pdf">Capítulo 1.</a>

#### 4.4.2.1. Admisibilidad
La admisibilidad establece que el valor de una heurística h(n), para un nodo específico n, debe ser no negativo y no debe superar el costo óptimo real h∗ (n) para alcanzar la meta desde ese mismo nodo. Este costo óptimo real, corresponde al costo mínimo acumulado de las acciones necesarias para alcanzar la meta desde el nodo n. Formalmente, la condición de admisibilidad se expresa como

∀n, 0 ≤ h(n) ≤ h∗ (n).

El algoritmo A* es óptimo en costo para búsqueda en árboles cuando utiliza una heurística admisible.

#### 4.4.2.2. Consistencia
Esta condición establece que una heurística h(n) es consistente si para cada nodo n y para cada nodo n′ sucesor de n generado mediante la acción a, se tiene

h(n) ≤ c(n, a, n′ ) + h(n′ ),

donde c(n, a, n′ ) es el costo de la acción que genera la transición entre n y n′ (ver Figura 6). Una heurística consistente es también admisible, pero no al contrario, es decir, una heurística admisible no necesariamente es consistente.

<p align="center">
  <img width="300" alt="GBFS" src="../resources/figures/consistencia.png" />
   <br>
  <em>Figura 6: Definición de consistencia. La heurística h(n) es consistente si su valor es menor o igual que la suma del costo de la acción que genera la transición entre n y n′ y la heurística del nodo n′.</em>
</p>

Bajo una heurística consistente, en A* cada estado es expandido como máximo una vez.

Para entender el funcionamiento de este algoritmo, considere el grafo de la Figura 7, en el cual los valores de heurística están sobre los nodos (en rojo), y los costos de las acciones se muestran sobre los enlaces (en azul). La heurística es escogida bajo la regla h(n) ≤ c(n, a, n′ ) + h(n′ ), asi, por ejemplo, para el nodo B se tiene h(B) = 5 ≤ c(B, a,C) + h(C) = 4 + 3 = 7. En este caso, hemos escogido un grafo para demostrar que, bajo una heurística consistente, al igual que sucede con un árbol, cada nodo es extraído una sola vez sin que sea necesario volver a analizarlo. Los pasos del algoritmo se describen en la Tabla 3. Observe que la ruta seleccionada es la óptima, es de-
cir, la que va por A,C, G con costo de 6.

<p align="center">
  <img width="300" alt="GBFS" src="../resources/figures/astar.png" />
   <br>
  <em>Figura 7: Árbol de búsqueda con heurística consistente.</em>
</p>

<div align="center">

| Paso | Nodo que se extrae | Nodo que ingresa, $f(n)$ | Estado de la cola | Observaciones |
| :---: | :---: | :--- | :--- | :--- |
| 1 | – | A, $f(A) = 4$ | `[(A, 4)]` | – |
| 2 | A | B, $f(B) = 6$, C, $f(C) = 6$ | `[(B, 6), (C, 6)]` | Empate: Suponga que en el siguiente paso sale B (ruta subóptima) |
| 3 | B | C, $f(C) = 8$ | `[(C, 8), (C, 6)]` | – |
| 4 | C | (G, 6) | `[(G, 6), (C, 8)]` | – |
| 5 | G | – | `[(C, 8)]` | Para llegar a la meta, cada nodo fue expandido una única vez. |

<p align="center"><em>Tabla 3: Comportamiento de la cola de prioridad para el grafo de la Figura 7.</em></p>
</div>

La implementación computacional de A* usada en nuestro simulador, está disponible en el siguiente enlace: <a href="https://github.com/daalmart/IA-ML-Book/blob/main/ch01/informed_search/astar.ipynb">A*.</a> En el enlace también encontrará ejemplos de uso para resolver problemas planteados como árboles de búsqueda.

---
## 📈 5. Guía de Laboratorio: Experimentos Sugeridos

### Ejercicio 1. Comparación DFS-BFS. 
Para el laberinto simple, ubique al agente en la posición más alejada de la meta, es decir, en la parte inferior izquierda (posición por defecto). Compare el número de nodos explorados y la ruta seguida por el agente entre los algoritmos DFS y BFS. Teniendo en cuenta que BFS realiza una búsqueda hacia lo ancho del árbol de búsqueda, explique por qué el número de nodos expandidos en BFS es menor que en el caso de DFS. 
### Ejercicio 2. Comparación DFS-BFS. 
Repita el caso anterior acercándo cada vez más el agente a la meta. ¿Por qué DFS sigue explorando más nodos que BFS?. 
### Ejercicio 3. Comparación BFS-UCS.
Para cualquiera de los dos laberintos, demuestre que BFS es un caso especial de UCS en el cual los costos de las acciones son iguales.
### Ejercicio 4. Impacto de los costos variables (BFS vs. UCS).
En el laberinto complejo, modifique con clic derecho el costo de todos (o algunos) de los nodos que conforman la ruta más corta hacia la meta asignándoles un valor alto (por ejemplo, 8). Ejecute BFS y luego UCS desde la misma posición inicial. Compare las rutas trazadas y los resultados en la ventana de estadísticas. Explique por qué BFS continúa seleccionando el camino más costoso mientras que UCS redirige al agente por una ruta más larga pero de menor costo acumulado.
### Ejercicio 5. Búsqueda informada vs. no informada (UCS vs. A*).
Usando cualquier laberinto, y partiendo de la posición por defecto, contraste el costo total de la ruta obtenida y la cantidad de nodos expandidos (coloreados con contorno negro) para los casos UCS y A*. Explique cómo la función de evaluación $f(n) = g(n) + h(n)$ permite a A* encontrar la misma ruta óptima que UCS explorando una porción significativamente menor del espacio de estados. Explique también, por qué hay diferencias en el número de nodos expandidos en los casos de A* con heurística Euclideana y Manhattan.
### Ejercicio 6. Optimalidad vs. Rapidez (A* vs GBFS).
En el laberinto complejo, incremente con clic derecho los costos de los nodos ubicados en la ruta más directa hacia la meta y ejecute GBFS (con cualquiera de sus dos heurísticas) frente a A*. Observe en la tabla de resultados el costo total de ambos recorridos. Teniendo en cuenta que GBFS evalúa únicamente $f(n) = h(n)$ e ignora el costo acumulado $g(n)$, explique por qué GBFS cae en una solución subóptima mientras que A* logra evitarla.
### Ejercicio 7. Admisibilidad y Consistencia.
Para cualquiera de los dos laberintos, identifique la ruta óptima seleccionada por A*. Demuestre que, dados los valores de heurística, siempre se cumplirán los principios de admisibilidad y consistencia sin importar los cambios en los valores de costo que se hagan. ¿Qué cambio sugiere para lograr una heurística no admisible?. ¿Qué cambio sugiere para lograr una heurística no consistente?

## 📘 Referencias

[1] S. J. Russell y P. Norvig, Artificial Intelligence: A Modern Approach, 4.ª ed. Hoboken, NJ, EE. UU.: Pearson, 2020.

[2] P. E. Hart, N. J. Nilsson, y B. Raphael, "A Formal Basis for the Heuristic Determination of Minimum Cost Paths," IEEE Transactions on Systems Science and Cybernetics, vol. 4, n.º 2, pp. 100–107, jul. 1968, doi: 10.1109/TSSC.1968.300136.

[3] S. M. LaValle, Planning Algorithms. Cambridge, Reino Unido: Cambridge University Press, 2006.

[4] A. Stentz, "Optimal and Efficient Path Planning for Partially-Known Environments," en Proceedings of the 1994 IEEE International Conference on Robotics and Automation (ICRA), San Diego, CA, EE. UU., 1994, pp. 3310–3317, doi: 10.1109/ROBOT.1994.351061.

[5] J. F. Kurose y K. W. Ross, Computer Networking: A Top-Down Approach, 8.ª ed. Hoboken, NJ, EE. UU.: Pearson, 2021.

[6] University of California, Berkeley, "CS 188 Fall 2026: Introduction to Artificial Intelligence," EECS Instructional Servers, Fall 2026. [Online]. Available: https://inst.eecs.berkeley.edu/~cs188/fa26/. [Accessed: Dec. 13, 2026].
