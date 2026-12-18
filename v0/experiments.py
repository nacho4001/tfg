"""
experiments.py
--------------
Experimento 1 de la memoria:
  compara topología (ER vs BA) × fracción de egoístas {0.2, 0.5, 0.8}
  con varias semillas, y genera CSV + figura resumen.

Uso:
  py experiments.py
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from dynamics import Params
from simulate import run_simulation

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
OUT = ROOT / "output"


def main() -> None:
    # --- Diseño experimental ---
    topologies = ["er", "ba"]       # factor A: arquitectura de la red
    fracs = [0.2, 0.5, 0.8]         # factor B: cuántos free-riders hay
    seeds = [0, 1, 2]               # repeticiones para media ± std
    ticks = 150
    n = 80
    # Baseline controlado: decisión por umbral de altruismo
    params = Params(decision="threshold")

    records: list[dict] = []

    # Barrido completo: cada combinación topo × f × seed
    for topo in topologies:
        for f_ego in fracs:
            for seed in seeds:
                rows = run_simulation(
                    topology=topo,
                    n=n,
                    ticks=ticks,
                    seed=seed,
                    frac_egoist=f_ego,
                    params=params,
                )
                # Nos quedamos con el estado FINAL del run
                last = rows[-1]
                records.append(
                    {
                        "topology": topo,
                        "frac_egoist": f_ego,
                        "seed": seed,
                        "pct_c": last["pct_c"],
                        "u_mean": last["u_mean"],
                        "w_mean": last["w_mean"],
                        "gini": last["gini"],
                    }
                )
                print(
                    f"{topo} f={f_ego} seed={seed}: "
                    f"%C={last['pct_c']:.1f} gini={last['gini']:.3f} u={last['u_mean']:.3f}"
                )

    # --- Guardar tabla resumen ---
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "exp1_summary.csv"
    fields = ["topology", "frac_egoist", "seed", "pct_c", "u_mean", "w_mean", "gini"]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(records)

    # --- Figura: media ± std de Gini, u y %C frente a fracción egoísta ---
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.5))
    metrics = [("gini", "Gini final"), ("u_mean", "u media final"), ("pct_c", "%C final")]

    for ax, (key, label) in zip(axes, metrics):
        for topo in topologies:
            xs, ys, yerr = [], [], []
            for f_ego in fracs:
                vals = [
                    r[key]
                    for r in records
                    if r["topology"] == topo and r["frac_egoist"] == f_ego
                ]
                xs.append(f_ego)
                ys.append(float(np.mean(vals)))
                yerr.append(float(np.std(vals)))
            ax.errorbar(xs, ys, yerr=yerr, marker="o", label=topo.upper())
        ax.set_xlabel("fracción egoísta")
        ax.set_ylabel(label)
        ax.set_xticks(fracs)
        ax.legend()

    fig.suptitle("Experimento 1 — topología × fracción egoísta (media ± std, 3 semillas)")
    fig.tight_layout()
    fig_path = FIG / "exp1_topology_vs_egoists.png"
    fig.savefig(fig_path, dpi=140)
    plt.close(fig)

    print(f"\nResumen CSV: {csv_path}")
    print(f"Figura:      {fig_path}")


if __name__ == "__main__":
    main()
