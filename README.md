# PilaMomento3 — Explorando redes con pilas

Práctica académica de Estructura de Datos (Universidad Cooperativa de Colombia). Un **grafo no dirigido** representa ocho equipos/servicios de una red universitaria simulada. Un DFS iterativo utiliza una **pila LIFO explícita** para mantener la ruta activa y documentar los retrocesos.

## Requisitos

- Python 3.10 o superior; sin dependencias externas.
- Datos de ejemplo: `datos/topologia_campus.json` (ocho nodos y ocho enlaces).

## Ejecución

```bash
python main.py demo
python main.py paso-a-paso
python -m unittest discover -s tests -v
```

El modo `paso-a-paso` espera que pulses Enter entre movimientos; resulta útil para la demostración o una captura auténtica.

## Diseño

- `pila_momento3/red.py`: carga y valida la topología JSON, y crea la lista de adyacencia simétrica.
- `pila_momento3/dfs.py`: DFS iterativo con pila `list[Marco]`; `append` inserta en la cima, `pop` retrocede, `pila[-1]` consulta la cima sin alterar el estado.
- `main.py`: presenta la traza completa o modo por pasos.
- `tests/test_dfs.py`: pruebas del orden, ciclos, retrocesos, errores y desconexión.
- `evidencias/`: diagrama del grafo, salida de la demo y registros de pruebas originales (`pruebas_unitarias.txt`) y de la auditoría (`pruebas_auditoria.txt`).

## Convención y análisis

Vecinos en orden alfabético. Desde R se visitan **R → A → C → E → D → B → F → G**. Los eventos ENTRAR y SALIR muestran la **pila de ruta activa**. DFS explora caminos en profundidad y puede alcanzar un nodo por una ruta más larga que la mínima.

El recorrido base sobre listas de adyacencia toma O(V + E) tiempo y usa O(V) espacio para la pila y los visitados. Esta implementación valida y normaliza la adyacencia, lo que añade O(V + E) espacio para la copia normalizada y hasta O(∑ d log d) tiempo de ordenación, donde d es el grado de cada nodo. La traza añade O(S) tiempo y espacio para copiar y guardar las pilas. S es la suma de los tamaños de esas copias y puede alcanzar O(V²) en un grafo con forma de camino.

Esta topología es **ficticia**. No se consulta ni accede a redes universitarias reales.

## Referencias

- Programiz. (s. f.). *Depth first search (DFS) algorithm*. https://www.programiz.com/dsa/graph-dfs
- VisuAlgo. (s. f.). *Graph traversal (DFS/BFS)*. https://visualgo.net/en/dfsbfs
