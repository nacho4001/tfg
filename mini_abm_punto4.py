"""
Punto 4 — Mini ABM sin NetworkX (ejercicio de aprendizaje).

20 agentes en un ANILLO: cada uno interactúa solo con el anterior y el siguiente.
Regla local: cooperar si altruism > 0.5.
Emergente: media de riqueza y %C / Gini a lo largo de los ticks.

La v0 del TFG (carpeta v0/) es la versión “de verdad” con grafos NetworkX.

Ejecutar:
    py mini_abm_punto4.py
"""

from __future__ import annotations

import random

# --- Parámetros globales del mini experimento ---
N = 20                 # número de agentes
T = 50                 # número de ticks
COST = 0.15            # coste de cooperar
BENEFIT_EACH = 0.12    # beneficio que recibe CADA vecino si i coopera
SEED = 0               # semilla → mismo resultado al repetir


def neighbors(i: int) -> list[int]:
    """
    Entorno local sin librería de grafos: anillo.
    El agente i está unido a i-1 e i+1 (con wrap: 0 ↔ N-1).
    """
    return [(i - 1) % N, (i + 1) % N]


def gini(wealth: list[float]) -> float:
    """
    Coeficiente de Gini de una lista de riquezas (>= 0).
    0 = igualdad; cerca de 1 = muy desigual.
    """
    xs = sorted(max(0.0, w) for w in wealth)
    total = sum(xs)
    if total <= 1e-12:
        return 0.0
    n = len(xs)
    # Fórmula discreta con pesos 1..n sobre la lista ordenada
    acc = sum((k + 1) * w for k, w in enumerate(xs))
    return (2 * acc) / (n * total) - (n + 1) / n


def main() -> None:
    """Orquesta init → bucle de ticks → impresión de métricas."""
    rng = random.Random(SEED)

    # --- INIT: estado de cada agente ---
    wealth = [1.0 for _ in range(N)]  # todos empiezan igual
    # ~30% cooperadores (altruism alto); el resto egoístas
    altruism = [0.9 if rng.random() < 0.3 else 0.2 for _ in range(N)]

    print(f"N={N} T={T} seed={SEED}")
    print(f"cooperadores iniciales (alpha>0.5): {sum(a > 0.5 for a in altruism)}/{N}")
    print(f"{'t':>4}  {'%C':>6}  {'w_mean':>8}  {'gini':>6}")
    print("-" * 32)

    for t in range(1, T + 1):
        # 1) DECIDIR (regla local; aún no cambiamos la riqueza)
        actions: list[str] = []
        for i in range(N):
            actions.append("C" if altruism[i] > 0.5 else "D")

        # 2) APLICAR efectos (message passing a vecinos del anillo)
        delta = [0.0] * N
        for i in range(N):
            if actions[i] == "C":
                delta[i] -= COST
                for j in neighbors(i):
                    delta[j] += BENEFIT_EACH

        # Actualizar riquezas (no bajar de 0)
        for i in range(N):
            wealth[i] = max(0.0, wealth[i] + delta[i])

        # 3) MÉTRICAS emergentes del sistema
        pct_c = 100.0 * sum(a == "C" for a in actions) / N
        w_mean = sum(wealth) / N
        g = gini(wealth)

        # Imprimir al inicio, cada 10 ticks y al final
        if t == 1 or t % 10 == 0 or t == T:
            print(f"{t:4d}  {pct_c:5.1f}%  {w_mean:8.3f}  {g:6.3f}")

    print("-" * 32)
    print("Piezas: agente=i | estado=wealth,altruism | entorno=anillo")
    print("        tick=for t | local=alpha>0.5→C | emergente=%C, w_mean, gini")


if __name__ == "__main__":
    # Solo corre main si ejecutas este archivo con: py mini_abm_punto4.py
    main()
