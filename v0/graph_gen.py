"""
graph_gen.py
------------
Genera el ENTORNO de la simulación: un grafo sintético (sin datos reales).

Cada nodo del grafo será un agente; las aristas definen quién interactúa con quién.
"""

from __future__ import annotations

import networkx as nx


def make_graph(topology: str, n: int, seed: int, p: float = 0.05, m: int = 3) -> nx.Graph:
    """
    Crea un grafo no dirigido con n nodos.

    Parámetros
    ----------
    topology : 'er' | 'ba'
        - er → Erdős–Rényi: cada pareja de nodos se conecta con probabilidad p
          (red “aleatoria”, grados parecidos).
        - ba → Barabási–Albert: nuevos nodos se enganchan a hubs
          (aparecen nodos muy conectados; útil para estudiar desigualdad/influencia).
    n : número de agentes/nodos.
    seed : semilla RNG → mismo grafo si repites el experimento.
    p : probabilidad de arista en ER.
    m : aristas que añade cada nodo nuevo en BA (debe ser < n).
    """
    topology = topology.lower()

    if topology == "er":
        # Red aleatoria clásica
        g = nx.erdos_renyi_graph(n, p, seed=seed)
    elif topology == "ba":
        # m no puede ser >= n; lo acotamos por seguridad
        m_eff = max(1, min(m, n - 1))
        g = nx.barabasi_albert_graph(n, m_eff, seed=seed)
    else:
        raise ValueError(f"Topología desconocida: {topology}")

    # Caso raro: ER con p muy bajo puede quedar sin aristas → subimos p un poco
    if g.number_of_edges() == 0 and n > 1:
        g = nx.erdos_renyi_graph(n, max(p, 2.0 / n), seed=seed)

    return g
