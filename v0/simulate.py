"""
simulate.py
-----------
Ejecuta UN run de la simulación v0 y guarda:
  - CSV con métricas por tick
  - PNG con 3 plots (%C, medias, Gini)

Uso:
  py simulate.py --topology ba --n 80 --ticks 150 --seed 0 --frac-egoist 0.5
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from dynamics import Params, init_state, step, utility
from graph_gen import make_graph
from metrics import summarize

# Carpetas de salida junto a este archivo
ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
OUT = ROOT / "output"


def run_simulation(
    topology: str,
    n: int,
    ticks: int,
    seed: int,
    frac_egoist: float,
    params: Params,
    p: float = 0.05,
    m: int = 3,
) -> list[dict[str, float]]:
    """
    Bucle principal ABM:
      init grafo + estado → for each tick: step → guardar métricas
    """
    # Entorno: red sintética
    g = make_graph(topology, n, seed=seed, p=p, m=m)
    # Estado inicial de agentes (riqueza + altruismo)
    wealth, altruism = init_state(n, frac_egoist, seed=seed + 1)
    # Utilidad inicial (antes del primer tick de acciones)
    u = utility(g, wealth, altruism)
    rng = np.random.default_rng(seed + 2)

    rows: list[dict[str, float]] = []
    for t in range(1, ticks + 1):
        # Un tick: decidir → payoffs → utilidad
        wealth, u, actions = step(g, wealth, altruism, params, rng)
        # Métricas emergentes de este instante
        stats = summarize(wealth, u, actions)
        stats["t"] = float(t)
        rows.append(stats)
    return rows


def save_csv(rows: list[dict[str, float]], path: Path) -> None:
    """Guarda la serie temporal en CSV (reproducible / para la memoria)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["t", "pct_c", "w_mean", "u_mean", "gini"]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in fields})


def save_plots(rows: list[dict[str, float]], path: Path, title: str) -> None:
    """Tres paneles: %C, medias (u y w), Gini a lo largo del tiempo."""
    path.parent.mkdir(parents=True, exist_ok=True)
    t = [r["t"] for r in rows]

    fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)

    # Panel 1: cooperación
    axes[0].plot(t, [r["pct_c"] for r in rows], color="#1f77b4")
    axes[0].set_ylabel("%C")
    axes[0].set_ylim(0, 100)

    # Panel 2: bienestar / riqueza medias
    axes[1].plot(t, [r["u_mean"] for r in rows], color="#2ca02c", label="u_mean")
    axes[1].plot(t, [r["w_mean"] for r in rows], color="#ff7f0e", alpha=0.8, label="w_mean")
    axes[1].legend(loc="best")
    axes[1].set_ylabel("medias")

    # Panel 3: desigualdad
    axes[2].plot(t, [r["gini"] for r in rows], color="#d62728")
    axes[2].set_ylabel("Gini(w)")
    axes[2].set_xlabel("tick")

    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def main() -> None:
    """Punto de entrada CLI: lee flags, simula, guarda CSV + figura."""
    p = argparse.ArgumentParser(description="TFG v0 — un run de simulación")
    p.add_argument("--topology", choices=["er", "ba"], default="ba")
    p.add_argument("--n", type=int, default=80, help="número de agentes")
    p.add_argument("--ticks", type=int, default=150, help="número de rondas")
    p.add_argument("--seed", type=int, default=0, help="semilla reproducible")
    p.add_argument("--frac-egoist", type=float, default=0.5, help="fracción con α bajo")
    p.add_argument("--decision", choices=["threshold", "greedy"], default="threshold")
    args = p.parse_args()

    params = Params(decision=args.decision)
    rows = run_simulation(
        topology=args.topology,
        n=args.n,
        ticks=args.ticks,
        seed=args.seed,
        frac_egoist=args.frac_egoist,
        params=params,
    )

    # Nombre de archivos según configuración
    tag = f"{args.topology}_n{args.n}_f{args.frac_egoist}_s{args.seed}"
    csv_path = OUT / f"run_{tag}.csv"
    fig_path = FIG / f"run_{tag}.png"
    save_csv(rows, csv_path)
    save_plots(rows, fig_path, title=f"v0 {tag}")

    print(f"CSV: {csv_path}")
    print(f"FIG: {fig_path}")
    print(
        f"final: %C={rows[-1]['pct_c']:.1f}  "
        f"u_mean={rows[-1]['u_mean']:.3f}  gini={rows[-1]['gini']:.3f}"
    )


if __name__ == "__main__":
    # Solo se ejecuta main() si lanzas este archivo directamente
    main()
