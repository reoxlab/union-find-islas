# Union-Find en Morelia: las islas que se fusionan — Reox Lab

Vídeo corto de la serie **Algoritmos en Morelia**: Union-Find abriendo calles del centro (radio de 2 000 m) de la más corta a la más larga; se mide el efecto de la compresión de caminos en saltos de búsqueda.

## Cifras medidas

- Islas iniciales: **3 204** → 1
- Calles que conectan: **3 203 (131,9 km)** de 4 382 revisadas
- Saltos de búsqueda: 9 788 sin compresión, **7 246 con compresión** (−26 %)

## Cómo correr

```sh
python3 modelo.py       # mide e imprime las cifras (cifras.json)
python3 test_modelo.py  # tests del modelo
python3 render.py       # vídeo 1080×1920, 45 s (necesita ffmpeg y PIL)
```

El grafo vial (`datos/morelia.json.gz`, 64 115 nodos y 77 782 tramos) se
descargó de OpenStreetMap con `descargar_grafo.py` (Overpass API) y se
reutiliza en toda la serie. La música es el tema propio de Reox Lab
(CC0 1.0), variante «ambiente» derivada del slug.

## Datos y licencias

Calles © colaboradores de OpenStreetMap, licencia ODbL.
Código y vídeo: Reox Lab. Simulado con Python.
