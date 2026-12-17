#!/usr/bin/env python3
"""Union-Find: las islas que se fusionan en Morelia (Reox Lab).

Las calles del centro (radio de 2 000 m desde la Catedral) se van
abriendo de la más corta a la más larga. Al principio cada cruce es una
isla; cada calle que une dos islas las fusiona, y las que caen dentro de
una misma isla sobran. Union-Find es la estructura que sabe en qué isla
está cada cruce casi al instante, gracias a la compresión de caminos:
se mide cuántos saltos ahorra frente a buscar sin comprimir.

Al ejecutarse imprime las cifras medidas y las guarda en cifras.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from grafo import cargar_grafo, subgrafo_radio

CENTRO = (19.7026, -101.1949)
RADIO_M = 2000.0


class UnionFind:
    """Conjuntos disjuntos con unión por tamaño y compresión de caminos.

    Cuenta los saltos que da ``raiz`` para poder medir el efecto de la
    compresión frente a la misma estructura sin comprimir.
    """

    def __init__(self, elementos, comprimir=True):
        """Crea una isla por elemento.

        Parámetros: iterable de elementos y si ``raiz`` comprime caminos.
        No devuelve nada.
        """
        self.padre = {e: e for e in elementos}
        self.tamano = {e: 1 for e in elementos}
        self.comprimir = comprimir
        self.saltos = 0
        self.componentes = len(self.padre)

    def raiz(self, elemento):
        """Raíz (representante) de la isla de un elemento.

        Parámetros: elemento buscado.
        Devuelve: representante de su conjunto; con compresión, el camino
        recorrido se acorta para las próximas búsquedas.
        """
        camino = []
        nodo = elemento
        while self.padre[nodo] != nodo:
            camino.append(nodo)
            nodo = self.padre[nodo]
            self.saltos += 1
        if self.comprimir:
            for paso in camino:
                self.padre[paso] = nodo
        return nodo

    def unir(self, a, b):
        """Fusiona las islas de a y b si eran distintas.

        Parámetros: dos elementos.
        Devuelve: True si hubo fusión (la calle conectó dos islas).
        """
        ra, rb = self.raiz(a), self.raiz(b)
        if ra == rb:
            return False
        if self.tamano[ra] < self.tamano[rb]:
            ra, rb = rb, ra
        self.padre[rb] = ra
        self.tamano[ra] += self.tamano[rb]
        self.componentes -= 1
        return True


def abrir_calles(nodos, aristas, comprimir=True):
    """Abre calles de la más corta a la más larga fusionando islas.

    Parámetros: nodos y aristas del recorte, y si Union-Find comprime.
    Devuelve: dict con calles aceptadas (fusionaron islas) en orden,
    componentes tras cada apertura aceptada, calles revisadas hasta
    conectar todo y saltos totales de búsqueda.
    """
    uf = UnionFind(nodos, comprimir=comprimir)
    aceptadas, componentes = [], [uf.componentes]
    revisadas = 0
    for a, b, longitud, _ in sorted(aristas, key=lambda e: e[2]):
        revisadas += 1
        if uf.unir(a, b):
            aceptadas.append((a, b, longitud))
            componentes.append(uf.componentes)
            if uf.componentes == 1:
                break
    return {"aceptadas": aceptadas, "componentes": componentes,
            "revisadas": revisadas, "saltos": uf.saltos,
            "componentes_final": uf.componentes}


def medir():
    """Abre las calles del centro con y sin compresión y mide todo.

    Devuelve: dict con nodos, vista, panel de animación y resultados de
    ambas corridas para cifras y tests.
    """
    nodos_todos, aristas_todas = cargar_grafo()
    nodos, aristas = subgrafo_radio(nodos_todos, aristas_todas,
                                    *CENTRO, RADIO_M)
    con = abrir_calles(nodos, aristas, comprimir=True)
    sin = abrir_calles(nodos, aristas, comprimir=False)

    segmentos = [(a, b, "dorado", 4) for a, b, _ in con["aceptadas"]]
    # Muestreo de componentes para el contador (un valor por tramo).
    valores = con["componentes"]
    paneles = [{
        "nombre": "Islas que se fusionan",
        "segmentos": segmentos, "marcas": [], "rutas": [],
        "contador": {"plantilla": "islas: {v}", "valores": valores},
    }]
    return {
        "nodos": nodos, "aristas_vista": aristas,
        "recuadro_ids": list(nodos), "paneles": paneles,
        "con_compresion": con, "sin_compresion": sin,
    }


def cifras(medicion):
    """Extrae las cifras publicables de una medición.

    Parámetros: el dict de ``medir``.
    Devuelve: dict JSON-serializable con islas iniciales, calles que
    conectan todo, km de la red y saltos con y sin compresión.
    """
    con, sin = medicion["con_compresion"], medicion["sin_compresion"]
    return {
        "cruces": len(medicion["nodos"]),
        "islas_iniciales": len(medicion["nodos"]),
        "calles_que_conectan": len(con["aceptadas"]),
        "calles_revisadas": con["revisadas"],
        "km_red": sum(l for _, _, l in con["aceptadas"]) / 1000.0,
        "saltos_con_compresion": con["saltos"],
        "saltos_sin_compresion": sin["saltos"],
        "ahorro_saltos_pct": 100.0 * (sin["saltos"] - con["saltos"])
        / max(sin["saltos"], 1),
    }


def main():
    """Mide, guarda cifras.json junto a este archivo e imprime el resumen."""
    datos = cifras(medir())
    ruta = Path(__file__).resolve().parent / "cifras.json"
    ruta.write_text(json.dumps(datos, indent=2, ensure_ascii=False))
    print(f"{datos['islas_iniciales']} islas → 1 con "
          f"{datos['calles_que_conectan']} calles "
          f"({datos['km_red']:.2f} km), revisadas "
          f"{datos['calles_revisadas']}")
    print(f"saltos: {datos['saltos_sin_compresion']} sin compresión, "
          f"{datos['saltos_con_compresion']} con compresión "
          f"({datos['ahorro_saltos_pct']:.1f} % menos)")


if __name__ == "__main__":
    main()
