# Hoja de ruta — Primer prototipo (v0) + dudas para tutores

**Objetivo de la próxima reunión:** enseñar algo **programado desde cero**, en entorno **sintético** (no datos reales), que ya muestre el bucle grafo → interacción → métricas.

**Nombre interno sugerido:** `society-graph-sim` / `tfg-bien-comun`

---

## 1. Alcance del v0 (qué entra / qué no)

### Entra (must-have)

- \(N\) agentes (empezar con **50–200**; demos con 30 también vale).
- Grafo **no dirigido** generado sintéticamente (al menos **2 topologías**: Erdős–Rényi + Barabási–Albert *o* Watts–Strogatz).
- Cada agente con:
  - riqueza \(w\)
  - vector corto \(\mathbf{v}\) (2–3 dims) **o** un escalar de “altruismo”
  - utilidad/felicidad \(u = f(\ldots)\) **explícita y documentada**
  - acción binaria por tick: **Cooperar (C)** / **No cooperar (D)** *(Prisoner’s dilemma / bien público local)*
- **Message passing** por vecinos: el efecto de la acción se propaga a los vecinos (externalidad).
- Bucle de \(T\) ticks (p. ej. 100–500).
- Logs + 3 plots: \(\bar{u}(t)\), Gini\((t)\), % cooperación\((t)\).
- README: cómo ejecutar 1 experimento reproduciendo semilla.

### No entra en v0 (aparcar)

- Datos censales / INE / encuestas reales  
- LLM  
- Hipergrafos  
- UI web  
- Aprendizaje por refuerzo  
- Multicapas (social + mercado separadas)  
- Opinión + economía a la vez con alta fidelidad (elige **economía-cooperación** como núcleo; opinión puede ser v0.1 si sobra tiempo)

---

## 2. Diseño concreto recomendado (para que puedas codear ya)

### 2.1 Estado del agente

```text
Agent:
  id: int
  w: float          # riqueza in [0, 1] o >0
  altruism: float   # α in [0, 1]  (arquetipo)
  u: float          # felicidad actual
```

**Arquetipos (3):**

| Nombre | altruism | Interpretación rápida |
|--------|----------|------------------------|
| Egoísta | 0.1 | Maximiza \(w\) propia |
| Mixto | 0.5 | Equilibrio |
| Cooperador | 0.9 | Valora el bien del vecindario |

### 2.2 Felicidad operativa (v0)

Propuesta simple (puedes cambiarla tras hablar con tutores):

\[
u_i = (1-\alpha_i)\, w_i + \alpha_i\, \bar{w}_{\mathcal{N}(i)} - \lambda\, \mathrm{Gini}_{\mathrm{local}}
\]

- \(\bar{w}_{\mathcal{N}(i)}\): riqueza media de vecinos (0 si aislado).  
- \(\lambda\) pequeño (p. ej. 0.1) o **0 en el primer commit**.  
- Documenta: *proxy utilitarista local + egoísmo*, no “felicidad filosófica completa”.

### 2.3 Acciones y message passing

Cada tick, agente \(i\) elige \(a_i \in \{C, D\}\):

| Acción | Efecto (ejemplo numérico ajustable) |
|--------|--------------------------------------|
| **C** | \(i\) paga coste \(c\); cada vecino gana beneficio \(b/deg(i)\) *(o \(b\) fijo)* |
| **D** | \(i\) gana \(d\) egoísta; vecinos 0 (o leve daño \(-\epsilon\)) |

**Decisión (greedy nivel 1):**  
Simula mentalmente \(u\) tras C y tras D (con el \(f\) de arriba) y elige el máximo.  
Variante fácil anti-determinismo: con probabilidad \(\varepsilon\) acción aleatoria.

**Orden del tick:**

1. Todos observan estado actual.  
2. Todos deciden \(a_i\) (sincronía).  
3. Aplicar efectos económicos (message passing de payoffs).  
4. Recalcular \(u_i\).  
5. Log métricas.

### 2.4 Métricas v0

- Media y mediana de \(u\)
- Gini de \(w\)
- Fracción de C
- (Opcional) tamaño del componente gigante / grado medio

### 2.5 Experimentos mínimos a llevar a la reunión

1. Misma regla, topología ER vs BA: ¿cambia desigualdad y cooperación?  
2. Barrido de % de egoístas: 0% → 100%.  
3. Un run con semilla fija enseñable en 1 minuto.

---

## 3. Estructura de carpetas sugerida

```text
tfg-sim/
  README.md
  requirements.txt
  src/
    graph_gen.py      # genera topologías
    agent.py          # estado + decisión
    dynamics.py       # tick + message passing
    metrics.py
    simulate.py       # CLI: python -m src.simulate --seed 0 ...
  experiments/
    run_baseline.py
  figures/            # output plots
  notes/
    modelo_v0.md      # ecuaciones y parámetros
```

### Dependencias mínimas

```text
networkx
numpy
matplotlib
```

---

## 4. Plan de trabajo hasta la próxima reunión (orden día a día)

| Paso | Qué hacer | Hecho cuando… |
|------|-----------|----------------|
| 1 | Repo + venv + README vacío | `pip install -r requirements.txt` ok |
| 2 | Generar grafo ER y BA; plot del grafo | PNG/ventana con nodos |
| 3 | Agentes en nodos con \(w,\alpha\) | Print de 5 agentes |
| 4 | Una ronda manual de payoffs C/D | Números cambian a mano |
| 5 | Bucle `simulate(T)` | CSV con columnas t, u_mean, gini, coop |
| 6 | Plots | 3 figuras guardadas |
| 7 | 2 experimentos del §2.5 | Capsula de 5 slides o markdown “resultados_v0” |
| 8 | Lista de dudas (abajo) priorizada | PDF/MD para enviar o llevar |

**Tiempo orientativo:** 1–2 semanas a ritmo suave; un fin de semana intensivo puede bastar para un v0 feo pero demostrable.

---

## 5. Conocimientos a adquirir **antes / mientras** programas el v0

### Imprescindibles (esta semana)

1. **NetworkX básico:** `gnp_random_graph`, `barabasi_albert_graph`, `neighbors`, grado.  
2. **NumPy:** arrays, media, operaciones elemento a elemento.  
3. **Gini:** fórmula e implementación (10 líneas).  
4. **Prisoner’s dilemma / bien público** a nivel intuición (coste/beneficio).  
5. Leer (resúmenes): modelo de **DeGroot** *o* contagio SIR — solo para vocabulario de message passing (aunque v0 sea económico).

### Importantes pero no bloqueantes

6. Small-world vs scale-free (qué fenómeno favorece cada uno).  
7. Schelling (segregación) — analogía de emergencia.  
8. Axelrod / evolución de cooperación en redes.

### Aparcar hasta después del v0

9. Teoría económica profunda, historia de las ideologías.  
10. Transformers / LLM internals.  
11. Hipergrafos.  
12. Inferencia bayesiana / fitting serio a encuestas.

### Recursos tipo (busca tú la edición; prioriza tutoriales cortos)

- Docs NetworkX “Graph generators”  
- Cualquier tutorial “Agent-based model python” de 30–60 min  
- Wikipedia/notes: Gini coefficient, Public goods game  
- Paper/tutorial survey muy alto nivel: “Opinion dynamics” o “Games on graphs” (solo intro)

---

## 6. Dudas y decisiones a plantear a Manuel / Oriol

Llévalas **priorizadas**. Marca con ★ lo que bloquea el v0.

### Modelo y alcance ★

1. ¿Os parece bien acotar el v0 a **juego de cooperación en red** (C/D) con utilidad \(u=(1-\alpha)w+\alpha\bar{w}_{vecinos}\), sin opinión ni LLM?  
2. ¿Preferís que el “núcleo de aprendizaje” sea **implementar el motor** (aunque usemos NetworkX para generar grafos), o queréis grafos **100% a mano** (listas de adyacencia propias)?  
3. ¿El TFG debe atacar **todas** las preguntas de la ficha o basta con **2 bien respondidas** + el resto como trabajo futuro?  
4. ¿Hipergrafos son requisito o visión a largo plazo?

### Felicidad / vectores ★

5. ¿Validáis una **única proxy escalar** de felicidad al inicio, con discusión filosófica en la memoria?  
6. ¿Cuántas dimensiones mínimas queréis en el vector de estado (1, 3, 5…)?  
7. ¿Los pesos \(\alpha\) deben ser **diseñados** (arquetipos) o ya pensáis en fitting a encuestas en este curso?

### Dinámica y economía

8. ¿Mercado libre lo modelamos como **ausencia de impuesto/redistribución** + acciones egoístas, o queréis un mercado de bienes explícito (oferta/demanda)?  
9. Para “Estado 0 vs Estado 1”, ¿un parámetro de **redistribución global** \(s\) os basta como primera palanca política?  
10. ¿Hay algún paper o modelo de referencia vuestro que debamos usar como base (y no reinventar)?

### Evaluación

11. ¿Qué consideráis **evidencia suficiente** de que el modelo “tiene sentido” en fase sintética? (¿solo sanity + sensibilidad, o pedís comparación con un resultado clásico reproducido?)  
12. ¿Reproducir un resultado conocido (p. ej. cooperación favorece redes con cierto clustering) debe ser un hito?

### Datos reales y LLM

13. ¿Calibración con censo/encuestas es **objetivo del curso** o **nice-to-have**?  
14. ¿LLM entra solo como extensión opcional?

### Organización

15. ¿Cadencia de reuniones (quincenal?) y canal preferente (correo)?  
16. ¿Formato de entregables intermedios (demo + 2 páginas)?  
17. ¿Confirmamos tutores (Manuel Hernández + Oriol Pujol) para el correo de formalización cuando abra el proceso?

### Matemática / formación

18. En la reunión se habló de base matemática: ¿hay algún refuerzo concreto (álgebra de grafos, probabilidad) que debáis que cubra ya?

---

## 7. Mini-guion para presentar el v0 (5–8 min)

1. Pregunta que atacas ahora: *“¿Cómo afecta la topología y la fracción de egoístas a la felicidad media y a la desigualdad?”*  
2. Modelo en 4 viñetas: grafo, estado, acción C/D, update.  
3. Demo: 1 run + 2 plots.  
4. Limitaciones honestas.  
5. Tres decisiones que necesitas de ellos (elige de la lista ★).  
6. Plan a 1 mes.

---

## 8. Criterios de “v0 listo”

- [ ] Se ejecuta con un comando y una semilla.  
- [ ] Código propio del bucle y de las reglas (no notebook único caótico).  
- [ ] Al menos 2 topologías y 1 barrido de parámetro.  
- [ ] Definición de \(u\) escrita en `notes/modelo_v0.md`.  
- [ ] Sabes explicar message passing en una frase.  
- [ ] Llevas dudas ★ contestables en sí/no o con alternativa A/B.

---

## 9. Después del v0 (puente a la hoja de ruta grande)

1. Añadir parámetro de redistribución \(s\) (escenarios mercado vs Estado).  
2. Segunda dinámica: opinión (DeGroot o voter) en la **misma** red o capa extra.  
3. Más métricas y sweeps sistemáticos.  
4. Redacción del estado del arte.  
5. Solo entonces: datos reales y/o LLM piloto.

---

## 10. Riesgos del prototipo (y mitigación)

| Riesgo | Mitigación |
|--------|------------|
| Ambición (“quiero modelar toda la política”) | Contrato v0 cerrado arriba |
| Modelo opaco | Pocos parámetros; tabla de valores por defecto |
| Determinismo aburrido | \(\varepsilon\)-greedy; varias semillas |
| Plots sin historia | Cada figura responde 1 pregunta |
| Perder tiempo en viz/UI | Matplotlib estático basta |
| Disco C: lleno (ya pasó) | Trabajar repo en `D:\` si hace falta |

---

*Complementa este archivo con `01_hoja_ruta_tfg.md` (visión completa y respuestas conceptuales largas).*
