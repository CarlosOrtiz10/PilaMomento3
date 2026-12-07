"""DFS iterativo con *pila de ruta activa* y registro de retrocesos.

Un frame conserva el nodo y el índice del próximo vecino por explorar.
El nodo solo se extrae de la pila cuando todos sus vecinos fueron tratados.
Por eso la pila representa una ruta DFS real, no un conjunto de pendientes.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass
class Marco:
    """Estado del recorrido al entrar en un nodo."""

    nodo: str
    proximo_vecino: int = 0


@dataclass(frozen=True)
class Evento:
    """Estado posterior a un movimiento de la pila, de base a cima."""

    paso: int
    accion: str
    nodo: str
    pila: tuple[str, ...]
    detalle: str


@dataclass(frozen=True)
class ResultadoDFS:
    visitas: tuple[str, ...]
    eventos: tuple[Evento, ...]
    enlaces_arbol: tuple[tuple[str, str], ...]


def dfs_con_pila(grafo: Mapping[str, Sequence[str]], origen: str) -> ResultadoDFS:
    """Recorre el componente del origen con pila LIFO explícita.

    El orden determinista se obtiene ordenando alfabéticamente los vecinos.
    Requiere que cada nodo vecino esté definido como clave del grafo.
    El recorrido base cuesta O(V + E) en tiempo y O(V) en pila y visitados.
    Normalizar la adyacencia usa O(V + E) de espacio adicional y ordenar
    cuesta hasta O(sum(d * log(d))), con d igual al grado de cada nodo.
    Copiar y conservar las pilas de los eventos añade O(S) en tiempo y
    espacio, donde S es la suma de sus tamaños y puede llegar a O(V²).
    """
    if origen not in grafo:
        raise ValueError(f"El nodo inicial {origen!r} no existe en el grafo")
    for nodo, vecinos in grafo.items():
        for vecino in vecinos:
            if vecino not in grafo:
                raise ValueError(f"El nodo {nodo!r} apunta a un nodo no definido: {vecino!r}")

    ordenados = {nodo: tuple(sorted(set(vecinos))) for nodo, vecinos in grafo.items()}
    visitados = {origen}
    visitas = [origen]
    pila = [Marco(origen)]  # LIFO: append() apila y pop() desapila.
    eventos = [Evento(1, "ENTRAR", origen, (origen,), "Nodo de inicio")]
    aristas_arbol: list[tuple[str, str]] = []

    while pila:
        actual = pila[-1]  # Consulta la cima sin retirarla.
        vecinos = ordenados[actual.nodo]

        if actual.proximo_vecino < len(vecinos):
            candidato = vecinos[actual.proximo_vecino]
            actual.proximo_vecino += 1
            if candidato in visitados:
                continue  # Impide ciclos y visitas duplicadas.

            visitados.add(candidato)
            visitas.append(candidato)
            aristas_arbol.append((actual.nodo, candidato))
            pila.append(Marco(candidato))
            eventos.append(
                Evento(len(eventos) + 1, "ENTRAR", candidato,
                       tuple(m.nodo for m in pila), f"Desde {actual.nodo}")
            )
        else:
            # Sin vecinos sin visitar: retrocede al padre de la ruta activa.
            terminado = pila.pop()
            eventos.append(
                Evento(len(eventos) + 1, "SALIR", terminado.nodo,
                       tuple(m.nodo for m in pila),
                       f"Retrocede a {pila[-1].nodo}" if pila else "Recorrido finalizado")
            )

    return ResultadoDFS(tuple(visitas), tuple(eventos), tuple(aristas_arbol))
