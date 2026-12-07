"""Punto de entrada de la práctica 3: DFS con pila y retroceso.

Uso: python main.py demo [--origen R]
     python main.py paso-a-paso [--origen R]
"""
from __future__ import annotations

import argparse
from pathlib import Path

from pila_momento3.dfs import dfs_con_pila
from pila_momento3.red import cargar_topologia

DATOS = Path(__file__).parent / "datos" / "topologia_campus.json"


def imprimir_demostracion(origen: str = "R", pausas: bool = False) -> None:
    nombres, grafo = cargar_topologia(DATOS)
    resultado = dfs_con_pila(grafo, origen)
    enlaces = sum(len(vecinos) for vecinos in grafo.values()) // 2
    print("=== PILAMOMENTO3 / RECORRIDO DFS CON PILA EXPLICITA ===")
    print(f"Escenario: campus simulado | nodos: {len(grafo)} | enlaces: {enlaces}")
    print(f"Origen: {origen} ({nombres[origen]}) | vecinos en orden alfabetico")
    print("Pila visible de BASE -> CIMA; la cima es el ultimo elemento.")
    print("-" * 94)
    print(f"{'PASO':<5} {'ACCION':<8} {'NODO':<5} {'PILA DESPUES DEL PASO':<30} DETALLE")
    print("-" * 94)
    for evento in resultado.eventos:
        pila_texto = " > ".join(evento.pila) if evento.pila else "(vacia)"
        print(f"{evento.paso:<5} {evento.accion:<8} {evento.nodo:<5} {pila_texto:<30} {evento.detalle}")
        if pausas:
            input("Enter para el siguiente paso...")
    print("-" * 94)
    print("SECUENCIA DE VISITAS: " + " -> ".join(resultado.visitas))
    print("ENLACES DEL ARBOL DFS: " + ", ".join(f"{a}-{b}" for a, b in resultado.enlaces_arbol))
    print(f"RESULTADO: {len(resultado.visitas)} nodos alcanzados, "
          f"{len(resultado.eventos)} eventos, pila vacia al finalizar.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulador DFS LIFO con registro de backtracking")
    parser.add_argument("modo", nargs="?", default="demo", choices=("demo", "paso-a-paso"))
    parser.add_argument("--origen", default="R", help="ID del nodo de inicio (por defecto, R)")
    args = parser.parse_args()
    try:
        imprimir_demostracion(args.origen, pausas=args.modo == "paso-a-paso")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
