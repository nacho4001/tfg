# Prototipo v0 — TFG redes + cooperación

Simulación multiagente en grafo sintético: agentes Cooperan (C) o No (D), los efectos se propagan a vecinos, se miden `%C`, utilidad media y Gini.

## Instalación

```powershell
cd C:\Users\nacho\Downloads\tfg\v0
py -m pip install -r requirements.txt
```

## Un run

```powershell
py simulate.py --topology ba --n 80 --ticks 150 --seed 0 --frac-egoist 0.5
```

Genera:

- `output/run_....csv`
- `figures/run_....png`

## Experimento 1

```powershell
py experiments.py
```

Compara ER vs BA × fracción de egoístas `{0.2, 0.5, 0.8}` (3 semillas).

## Parámetros útiles

| Flag | Default | Significado |
|------|---------|-------------|
| `--topology` | `ba` | `er` o `ba` |
| `--n` | 80 | agentes |
| `--ticks` | 150 | rondas |
| `--frac-egoist` | 0.5 | fracción con α bajo |
| `--decision` | `threshold` | o `greedy` |

## Qué no incluye (aún)

Datos reales, LLM, hipergrafos, UI web, opinión.
