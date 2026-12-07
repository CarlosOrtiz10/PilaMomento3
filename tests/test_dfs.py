"""Pruebas reproducibles sin dependencias externas."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from pila_momento3.dfs import dfs_con_pila
from pila_momento3.red import cargar_topologia

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "datos" / "topologia_campus.json"


class TestDFS(unittest.TestCase):
    def setUp(self) -> None:
        self.nombres, self.grafo = cargar_topologia(DATOS)

    def test_visitas_esperadas(self) -> None:
        self.assertEqual(dfs_con_pila(self.grafo, "R").visitas,
                         ("R", "A", "C", "E", "D", "B", "F", "G"))

    def test_todos_los_nodos_visitados_una_vez(self) -> None:
        res = dfs_con_pila(self.grafo, "R")
        self.assertEqual(set(res.visitas), set(self.grafo))
        self.assertEqual(len(res.visitas), len(set(res.visitas)))

    def test_lifo_y_pila_vacia_al_terminar(self) -> None:
        eventos = dfs_con_pila(self.grafo, "R").eventos
        self.assertEqual(eventos[0].pila, ("R",))
        self.assertEqual(eventos[-1].pila, ())
        self.assertEqual(sum(e.accion == "ENTRAR" for e in eventos), 8)
        self.assertEqual(sum(e.accion == "SALIR" for e in eventos), 8)
        for anterior, actual in zip(eventos, eventos[1:]):
            if actual.accion == "ENTRAR":
                self.assertEqual(actual.pila[:-1], anterior.pila)
            else:
                self.assertEqual(anterior.pila[:-1], actual.pila)

    def test_retrocesos_concretos(self) -> None:
        eventos = dfs_con_pila(self.grafo, "R").eventos
        self.assertTrue(any(e.nodo == "D" and e.pila == ("R", "A", "C", "E")
                            for e in eventos if e.accion == "SALIR"))
        self.assertTrue(any(e.nodo == "A" and e.pila == ("R",)
                            for e in eventos if e.accion == "SALIR"))

    def test_retroceso_a_nodo_de_id_vacio(self) -> None:
        grafo = {"": ("A",), "A": ("",)}
        retroceso, fin = dfs_con_pila(grafo, "").eventos[-2:]
        self.assertEqual(retroceso.pila, ("",))
        self.assertTrue(retroceso.detalle.startswith("Retrocede a "))
        self.assertEqual(fin.pila, ())
        self.assertEqual(fin.detalle, "Recorrido finalizado")

    def test_ciclo_no_produce_bucle_infinito(self) -> None:
        grafo = {"A": ("B", "C"), "B": ("A", "C"), "C": ("A", "B")}
        self.assertEqual(dfs_con_pila(grafo, "A").visitas, ("A", "B", "C"))

    def test_componente_desconectado(self) -> None:
        grafo = {"A": ("B",), "B": ("A",), "Z": ()}
        self.assertEqual(dfs_con_pila(grafo, "A").visitas, ("A", "B"))

    def test_origen_inexistente(self) -> None:
        with self.assertRaisesRegex(ValueError, "no existe"):
            dfs_con_pila(self.grafo, "X")

    def test_vecino_inexistente(self) -> None:
        with self.assertRaisesRegex(ValueError, "no definido"):
            dfs_con_pila({"A": ("X",)}, "A")

    def test_topologia_nodos_y_enlaces(self) -> None:
        self.assertEqual(len(self.nombres), 8)
        self.assertEqual(sum(map(len, self.grafo.values())) // 2, 8)
        for a, vecinos in self.grafo.items():
            for b in vecinos:
                self.assertIn(a, self.grafo[b])

    def test_orden_independiente_del_orden_de_entrada(self) -> None:
        grafo = {"R": ["B", "A"], "A": ["R"], "B": ["R"]}
        self.assertEqual(dfs_con_pila(grafo, "R").visitas, ("R", "A", "B"))


class TestCLI(unittest.TestCase):
    def test_origen_inexistente_muestra_error_de_argumento(self) -> None:
        resultado = subprocess.run(
            [sys.executable, str(RAIZ / "main.py"), "demo", "--origen", "X"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(resultado.returncode, 2)
        self.assertIn("error: El nodo inicial 'X' no existe en el grafo", resultado.stderr)
        self.assertNotIn("Traceback", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
