"""Tests de union-find-islas: todo queda conectado con n−1 calles.

Se corren con ``python3 -m pytest test_modelo.py`` o directamente con
``python3 test_modelo.py`` (sin pytest) desde esta carpeta.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import medir

_MEDICION = None


def medicion():
    """Devuelve la medición compartida, calculándola una sola vez."""
    global _MEDICION
    if _MEDICION is None:
        _MEDICION = medir()
    return _MEDICION

def test_todo_conectado():
    """Al final queda una sola isla y se aceptaron n−1 calles."""
    m = medicion()
    con = m["con_compresion"]
    assert con["componentes_final"] == 1
    assert len(con["aceptadas"]) == len(m["nodos"]) - 1


def test_componentes_decrecen_de_uno_en_uno():
    """Cada fusión reduce las islas exactamente en una."""
    m = medicion()
    valores = m["con_compresion"]["componentes"]
    assert valores[0] == len(m["nodos"]) and valores[-1] == 1
    assert all(a - b == 1 for a, b in zip(valores, valores[1:]))


def test_compresion_ahorra_saltos():
    """Con compresión de caminos se dan menos saltos de búsqueda."""
    m = medicion()
    assert m["con_compresion"]["saltos"] < m["sin_compresion"]["saltos"]
    assert m["con_compresion"]["aceptadas"] == \
        m["sin_compresion"]["aceptadas"]

if __name__ == "__main__":
    for nombre, funcion in sorted(globals().items()):
        if nombre.startswith("test_"):
            funcion()
            print(f"OK {nombre}")
    print("todos los tests en verde")
