"""
metrics.py
----------
Métricas GLOBALES (emergentes): se calculan mirando a todos los agentes,
no son atributos internos de un solo nodo.
"""

from __future__ import annotations

import numpy as np


def gini(wealth: np.ndarray) -> float:
    """
    Coeficiente de Gini de la riqueza.

    0  → igualdad perfecta (todos igual)
    →1 → máxima desigualdad (uno concentra casi todo)

    wealth: array 1D de riquezas (se truncan valores negativos a 0).
    """
    # Ordenar de menor a mayor (fórmula discreta estándar)
    xs = np.sort(np.maximum(wealth, 0.0))
    total = xs.sum()

    # Si no hay riqueza, no hay desigualdad que medir
    if total <= 1e-12:
        return 0.0

    n = xs.size
    # Pesos 1,2,...,n en el orden creciente
    weights = np.arange(1, n + 1, dtype=np.float64)
    return float((2.0 * (weights * xs).sum()) / (n * total) - (n + 1) / n)


def summarize(wealth: np.ndarray, utility: np.ndarray, actions: list[str]) -> dict[str, float]:
    """
    Resume el estado del sistema en un tick.

    Devuelve:
      pct_c  — % de agentes que eligieron Cooperar (C)
      w_mean — riqueza media
      u_mean — utilidad media (proxy de “felicidad”)
      gini   — desigualdad de riqueza
    """
    n = len(actions)
    # Fracción de C en tanto por ciento
    pct_c = 100.0 * sum(a == "C" for a in actions) / max(n, 1)

    return {
        "pct_c": pct_c,
        "w_mean": float(np.mean(wealth)),
        "u_mean": float(np.mean(utility)),
        "gini": gini(wealth),
    }
