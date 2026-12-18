# Qué hace el código de la v0

## Objetivo

Prototipo mínimo del TFG: una **sociedad sintética** en un **grafo**. Cada tick los agentes eligen **C** (cooperar) o **D** (no cooperar); cooperar cuesta y beneficia a los vecinos (**message passing** de payoffs). Se registran métricas emergentes: **%C**, **utilidad media**, **Gini** de riqueza.

## Flujo general

```text
make_graph → init_state → (loop) decidir → payoffs → utilidad → métricas → CSV/plots
```

## Archivos

### `graph_gen.py` — entorno (la red)

- `make_graph(topology, n, seed, ...)` crea:
  - **`er`**: Erdős–Rényi (enlaces al azar).
  - **`ba`**: Barabási–Albert (hubs).

Sin datos reales: la red es artificial y reproducible con `seed`.

### `dynamics.py` — agentes y un tick

- **`Params`**: coste `c`, beneficio `b`, ganancia de desertar `d`, umbral de altruismo, modo `threshold`/`greedy`, ruido `epsilon`.
- **`init_state`**: todos empiezan con riqueza `w0`; una fracción `frac_egoist` recibe α bajo (egoísta), el resto α alto (cooperador).
- **`utility`**:  
  \(u_i = (1-\alpha_i) w_i + \alpha_i \bar{w}_{\mathrm{vecinos}}\).
- **`decide_actions`**:
  - *threshold:* C si \(\alpha > 0.5\).
  - *greedy:* elige C/D estimando qué acción deja mejor \(u_i\) tras un paso.
- **`apply_payoffs`**: aplica costes/beneficios en el grafo (externalidades locales).
- **`step`**: un tick completo síncrono (decidir todos → aplicar → recalcular \(u\)).

### `metrics.py`

- **`gini`**: desigualdad de la lista de riquezas.
- **`summarize`**: %C, medias de \(w\) y \(u\), Gini.

### `simulate.py` — un experimento concreto

1. Parsea argumentos CLI.  
2. Corre `ticks` pasos.  
3. Guarda CSV + figura de 3 paneles (%C, medias, Gini).

### `experiments.py` — Experimento 1 de la memoria

Barrido:

- topologías `{er, ba}`  
- fracción egoísta `{0.2, 0.5, 0.8}`  
- 3 semillas  

Exporta `output/exp1_summary.csv` y `figures/exp1_topology_vs_egoists.png`.

## Relación con el mini del anillo

`mini_abm_punto4.py` usaba vecinos fijos en círculo. Aquí los vecinos los define **NetworkX** según la topología; el bucle (decidir → aplicar → medir) es el mismo concepto ABM.

## Cómo interpretarlo en la memoria

- **%C** con decisión *threshold* refleja sobre todo la composición de arquetipos (casi no “aprende”).  
- **Gini** y **\(u\)** sí dependen de quién está conectado con quién → ahí se ve el efecto de la **arquitectura relacional**.  
- Para dinámicas de decisión más ricas, usar `--decision greedy` o añadir ruido `epsilon` en `Params`.
