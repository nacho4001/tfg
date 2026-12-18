"""
dynamics.py
-----------
Núcleo del MOTOR: estado de los agentes, cómo deciden (C/D),
cómo se aplican los payoffs (message passing) y un tick completo.
"""

from __future__ import annotations

from dataclasses import dataclass

import networkx as nx
import numpy as np


@dataclass
class Params:
    """Parámetros económicos / de decisión del modelo."""

    cost: float = 0.15              # lo que PAGA quien coopera (C)
    benefit: float = 0.10           # lo que RECIBE cada vecino si alguien coopera
    defect_gain: float = 0.0        # ganancia egoísta al no cooperar (D); 0 = baseline
    altruism_threshold: float = 0.5 # umbral: alpha > esto → C (modo threshold)
    decision: str = "threshold"     # 'threshold' | 'greedy'
    epsilon: float = 0.0            # ruido: probabilidad de invertir la acción


def init_state(
    n: int,
    frac_egoist: float,
    seed: int,
    w0: float = 1.0,
    alpha_ego: float = 0.2,
    alpha_coop: float = 0.9,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Inicializa el ESTADO de n agentes.

    - wealth[i]   : riqueza inicial (todos empiezan igual en w0)
    - altruism[i] : α del arquetipo
        * con probabilidad frac_egoist → egoísta (alpha_ego)
        * si no → cooperador (alpha_coop)

    seed controla el azar → experimentos reproducibles.
    """
    rng = np.random.default_rng(seed)
    wealth = np.full(n, w0, dtype=np.float64)
    # Asignación aleatoria de arquetipos según la fracción pedida
    altruism = np.where(rng.random(n) < frac_egoist, alpha_ego, alpha_coop)
    return wealth, altruism


def neighbor_mean_wealth(g: nx.Graph, wealth: np.ndarray, i: int) -> float:
    """Riqueza media de los vecinos de i (0 si no tiene vecinos)."""
    nb = list(g.neighbors(i))
    if not nb:
        return 0.0
    return float(wealth[nb].mean())


def utility(g: nx.Graph, wealth: np.ndarray, altruism: np.ndarray) -> np.ndarray:
    """
    Utilidad / proxy de “felicidad” de cada agente:

        u_i = (1 - α_i) * w_i  +  α_i * media_riqueza_vecinos

    α alto → valora más el bienestar del vecindario.
    α bajo → valora más su propia riqueza.
    """
    u = np.zeros(len(wealth), dtype=np.float64)
    for i in range(len(wealth)):
        w_nb = neighbor_mean_wealth(g, wealth, i)
        a = altruism[i]
        u[i] = (1.0 - a) * wealth[i] + a * w_nb
    return u


def decide_actions(
    g: nx.Graph,
    wealth: np.ndarray,
    altruism: np.ndarray,
    params: Params,
    rng: np.random.Generator,
) -> list[str]:
    """
    REGLA LOCAL: cada agente elige 'C' (cooperar) o 'D' (no cooperar).

    Modos:
      - threshold: C si α > umbral (simple, controlado; %C ≈ composición de arquetipos)
      - greedy:    elige la acción que maximiza su u estimada tras un paso

    epsilon > 0 introduce ruido (a veces hace lo contrario).
    Importante: aquí NO se modifica la riqueza; solo se decide.
    """
    n = len(wealth)
    actions: list[str] = []

    # --- Modo umbral (baseline del experimento 1) ---
    if params.decision == "threshold":
        for i in range(n):
            a = "C" if altruism[i] > params.altruism_threshold else "D"
            # Ruido opcional: invertir la decisión
            if params.epsilon > 0 and rng.random() < params.epsilon:
                a = "C" if a == "D" else "D"
            actions.append(a)
        return actions

    # --- Modo greedy: simula mentalmente C y D y se queda con la mejor u_i ---
    for i in range(n):
        best = "D"
        best_u = -1e18
        for cand in ("C", "D"):
            # Copia temporal de riquezas para estimar el efecto de esta acción
            w = wealth.copy()
            if cand == "C":
                w[i] -= params.cost
                for j in g.neighbors(i):
                    w[j] += params.benefit
            else:
                w[i] += params.defect_gain
            w = np.maximum(w, 0.0)  # la riqueza no baja de 0
            w_nb = neighbor_mean_wealth(g, w, i)
            u_i = (1.0 - altruism[i]) * w[i] + altruism[i] * w_nb
            if u_i > best_u:
                best_u = u_i
                best = cand
        if params.epsilon > 0 and rng.random() < params.epsilon:
            best = "C" if best == "D" else "D"
        actions.append(best)
    return actions


def apply_payoffs(
    g: nx.Graph,
    wealth: np.ndarray,
    actions: list[str],
    params: Params,
) -> np.ndarray:
    """
    MESSAGE PASSING de payoffs (externalidades en el grafo).

    Para cada agente i:
      - Si C: i pierde 'cost'; CADA vecino gana 'benefit'
      - Si D: i gana 'defect_gain' (por defecto 0)

    Se acumulan todos los deltas y luego se aplican a la vez (tick síncrono).
    """
    delta = np.zeros_like(wealth)
    for i, act in enumerate(actions):
        if act == "C":
            delta[i] -= params.cost
            for j in g.neighbors(i):
                delta[j] += params.benefit
        else:
            delta[i] += params.defect_gain
    # Nueva riqueza, sin negativos
    return np.maximum(wealth + delta, 0.0)


def step(
    g: nx.Graph,
    wealth: np.ndarray,
    altruism: np.ndarray,
    params: Params,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """
    Un TICK completo (síncrono):

      1) todos deciden C/D
      2) se aplican payoffs en el grafo
      3) se recalcula la utilidad u

    Devuelve: (wealth nueva, utility, lista de acciones).
    """
    actions = decide_actions(g, wealth, altruism, params, rng)
    wealth = apply_payoffs(g, wealth, actions, params)
    u = utility(g, wealth, altruism)
    return wealth, u, actions
