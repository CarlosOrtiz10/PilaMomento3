"""Lectura y validación de una topología de red simulada en JSON."""
from __future__ import annotations

import json
from pathlib import Path


def cargar_topologia(ruta: str | Path) -> tuple[dict[str, str], dict[str, tuple[str, ...]]]:
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    nombres = datos["nodos"]
    if not isinstance(nombres, dict) or not nombres:
        raise ValueError("La topología debe contener nodos identificados")

    adyacencia: dict[str, set[str]] = {identificador: set() for identificador in nombres}
    for arista in datos["enlaces"]:
        if not isinstance(arista, list) or len(arista) != 2:
            raise ValueError("Cada enlace debe contener exactamente dos nodos")
        a, b = arista
        if a not in adyacencia or b not in adyacencia:
            raise ValueError("El enlace hace referencia a un nodo inexistente")
        if a == b:
            raise ValueError("No se permiten autoenlaces en esta práctica")
        adyacencia[a].add(b)
        adyacencia[b].add(a)  # Grafo no dirigido.
    return nombres, {n: tuple(sorted(vecinos)) for n, vecinos in adyacencia.items()}
