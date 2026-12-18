# Hoja de ruta del TFG

**Título (propuesta):** Libre mercado, influencia y bien común: simulación de dinámicas socioeconómicas en redes complejas  
**Tutores:** Manuel Hernández · Oriol Pujol  
**Ámbito:** Redes complejas · Ciencias sociales computacionales  
**Enfoque acordado:** prototipo **desde cero**, entorno **totalmente simulado** primero; datos reales (censo, encuestas) más adelante.

---

## 1. Respuestas a tus preguntas (con opciones)

### 1.1 ¿Qué investigar **antes** de programar?

Prioridad alta (bloquean el diseño del prototipo):

| Área | Qué aprender (nivel TFG) | Para qué |
|------|--------------------------|----------|
| Grafos | Nodos, aristas, grado, caminos, componentes; grafos dirigidos vs no; peso en aristas | Representar la sociedad |
| Simulación multiagente (ABM) | Agente, estado, entorno, tick/ronda, reglas locales → emergente global | Bucle de simulación |
| Message passing / difusión | Idea de “pasar info a vecinos y actualizar estado” (SIR, voter model, DeGroot, GNN a alto nivel) | Dinámica del grafo |
| Utilidad / felicidad | Función escalar a partir de un vector de atributos | Objetivo medible del modelo |
| Validación de modelos | Sanity checks, sensibilidad, escenarios, “condiciones de validez” (como dijeron en la reunión) | Saber si “tiene sentido” |

Prioridad media (paralelo o justo después del v0):

- Economía política básica: mercado, externalidades, bienes públicos, desigualdad (Gini).
- Filosofía política operativa (no historiográfica): ejes libertad–igualdad, Estado mínimo vs Estado fuerte.
- Redes complejas: small-world, scale-free, homofilia, comunidades.
- (Opcional más tarde) LLM: tokens, prompt, temperatura, coste, no-determinismo.

**Regla práctica:** no hace falta ser experto en economía/filosofía para el v0; sí hace falta **definir 1–2 preguntas de investigación** y **métricas** antes de codear mucho.

---

### 1.2 ¿Cómo modelaremos el grafo?

**Nodo = agente** (persona). Atributos típicos (elige un subconjunto pequeño al inicio):

- Recursos / riqueza \(w\)
- Vector de “necesidades o valores” \(\mathbf{v}\) (salud, seguridad, estatus, altruismo…)
- Opinión / ideología \(o\) (escalar o 2D)
- Felicidad / utilidad \(u = f(\mathbf{v}, w, \ldots)\)
- (Más adelante) rasgos de personalidad / tipo de agente

**Arista = relación** (amistad, comercio, influencia, vecindad). Opciones:

| Opción | Descripción | Cuándo usarla |
|--------|-------------|----------------|
| **A. Grafo simple no dirigido** | “Conozco / interactúo con” | **Recomendada para v0** |
| **B. Grafo dirigido** | Influencia asimétrica (A escucha a B, no al revés) | Polarización / opinión |
| **C. Multigrafo / capas** | Capa social + capa económica | Cuando separes “hablar” de “intercambiar” |
| **D. Hipergrafo** (“grafo de grafos”) | Grupos (familia, empresa, barrio) como hiperaristas | Fase avanzada (aparece en la ficha del proyecto) |

**Topologías iniciales (sintéticas, sin datos reales):**

1. Erdős–Rényi (aleatorio) — baseline.
2. Small-world (Watts–Strogatz) — muchos lazos locales + pocos puentes.
3. Scale-free (Barabási–Albert) — hubs; útil para “minoría influyente”.
4. Comunidades (planted partition / SBM) — grupos ideológicos.

Pesos de arista \(w_{ij}\): fuerza del vínculo (confianza, frecuencia de interacción). En v0 puede ser **1** (sin pesos) o un escalar fijo.

---

### 1.3 ¿Cómo hacer el paso de mensajes (*message passing*)?

Idea central (la de la reunión): en cada tick, cada nodo **recibe información de sus vecinos**, la agrega y **actualiza su estado**.

Esqueleto mínimo:

```text
para cada tick t:
  para cada nodo i:
    mensajes = [estado(j) para j vecino de i]   # o solo una proyección
    agregado = AGG(mensajes, pesos_arista)
    estado(i) = UPDATE(estado(i), agregado, reglas_entorno)
  (opcional) actualizar aristas / topología
  registrar métricas globales
```

**Familias de message passing** (elige una para v0):

| Familia | Qué “pasa” | UPDATE típico | Encaje TFG |
|---------|------------|---------------|------------|
| **Difusión / contagio (SIR-like)** | Idea, rumor, norma | Prob. de adoptar | Fake news / influencia |
| **Promedio (DeGroot)** | Opinión escalar | \(o_i \leftarrow \sum a_{ij} o_j\) | Consenso / polarización suave |
| **Voter / Ising** | Etiqueta discreta | Copiar vecino al azar | Dos bandos |
| **Intercambio económico** | Dinero / bien | Transferencia según regla | Mercado / desigualdad |
| **Utilidad social** | Impacto en \(u\) del otro | \(u_i\) sube ⇒ \(u_j\) baja o sube (externalidad) | Bien común vs egoísmo |
| **GNN-style** (más tarde) | Embeddings | MLP + aggregate | Solo si aporta; no necesario al inicio |

**Para el primer prototipo (recomendación):**  
Message passing **económico-social simple**:

- Cada agente elige una acción: *cooperar / no cooperar* o *intercambiar / acumular*.
- El mensaje es el efecto de esa acción sobre vecinos (p. ej. +Δu a vecinos si coopera, +Δw a sí si no).
- Agregación: suma ponderada por peso de arista.

Eso conecta directamente con las preguntas de la ficha: mercado libre, bien común, influencia.

---

### 1.4 ¿Cómo funcionan / se deciden los “pesos de los vectores”?

Hay **dos tipos de “pesos”** distintos; no los mezcles:

1. **Pesos del vector de estado / preferencias** \(\mathbf{v}\)  
   Componentes: salud, riqueza relativa, estatus, altruismo…  
   La felicidad suele ser \(u_i = \mathbf{\alpha}^\top \mathbf{v}_i\) (o no lineal).

2. **Pesos de las aristas** \(a_{ij}\)  
   Cuánto influye \(j\) en \(i\) en el message passing.

**Cómo fijar \(\mathbf{\alpha}\) y \(\mathbf{v}\) (opciones):**

| Opción | Cómo | Pros | Contras |
|--------|------|------|---------|
| **Manual / diseño** | Tú defines \(\mathbf{\alpha}\) y rangos de \(\mathbf{v}\) | Control total, interpretable | Arbitrario |
| **Tipos de agente** | 3–5 arquetipos (egoísta, cooperador, mixtos) con \(\mathbf{\alpha}\) distintos | Encaja con “conservadores/liberales” de la reunión | Sigue siendo diseño |
| **Aleatorio acotado** | \(\mathbf{v}, \mathbf{\alpha}\) ~ Uniforme/Dirichlet | Diversidad rápida | Difícil de interpretar |
| **Fitting a encuestas** (fase datos reales) | Ajustar para reproducir World Happiness / CIS / Eurobarómetro | Anclado a realidad | Más difícil; **después** del v0 |
| **Aprendizaje** | Optimizar \(\mathbf{\alpha}\) para un objetivo | Potente | Fuera de alcance temprano |

**Recomendación v0:** 2–4 componentes en \(\mathbf{v}\), \(\mathbf{\alpha}\) fijo por arquetipo, documentado en una tabla. La frase de la reunión (“dos líneas de código que cambian los pesos”) = la regla UPDATE que mezcla estado propio + mensajes vecinos.

---

### 1.5 ¿Cómo decide cada agente qué hacer?

Espectro de complejidad (sube de nivel solo cuando el inferior ya funciona):

| Nivel | Mecanismo de decisión | ¿LLM? | Uso |
|-------|----------------------|-------|-----|
| **0** | Regla fija: si \(u < \theta\) entonces cooperar | No | Smoke test |
| **1** | Utilidad esperada: elige acción \(a\) que maximiza \(u_i\) inmediato (greedy) | No | **v0 recomendado** |
| **2** | Utilidad + ruido (softmax / ε-greedy) | No | Menos determinista |
| **3** | Reglas por arquetipo + memoria corta | No | Heterogeneidad |
| **4** | Aprendizaje (Q-learning simple) | No | Fase intermedia |
| **5** | LLM con prompt de personalidad + estado observado | Sí | Experimento opcional / capítulo “extensión” |

**Importante (reunión):** el LLM es *opcional y posterior*. Primero demuestra dinámicas con reglas claras; si no, no sabrás si el caos viene del modelo social o del LLM.

---

### 1.6 ¿Herramientas para el primer prototipo?

**Stack recomendado (mínimo viable, desde cero):**

| Pieza | Herramienta | Motivo |
|-------|-------------|--------|
| Lenguaje | **Python 3.11+** | Ecosistema científico |
| Grafos | **NetworkX** (o dicts propios + NetworkX solo para métricas/viz) | Rápido; puedes reimplementar el núcleo |
| Numérico | **NumPy** | Vectores de estado |
| Viz | **Matplotlib** (+ opcional PyVis/Plotly) | Series temporales + grafo |
| Experiments | Scripts + **CSV/JSON** de resultados | Reproducibilidad |
| Repo | **Git** | Historial |
| Notebooks | Jupyter (opcional) | Exploración; el “motor” mejor en `.py` |

**Qué NO hace falta al inicio:** Mesa, Agents.jl, bases de datos, web app, GPU, APIs de LLM, datos del INE.

**“Desde cero” en la práctica:** tú escribes el bucle `tick`, las reglas UPDATE y las métricas. NetworkX puede generar topologías y calcular grado/centralidad sin “hacerte el TFG”.

---

### 1.7 Economía de mercado y filosofías políticas: ¿qué saber?

No necesitas un grado en economía. Necesitas **mapear ideologías → parámetros del simulador**.

#### Ejes útiles (operativos)

1. **Intervención del Estado** \(s \in [0,1]\): 0 = laissez-faire; 1 = Estado asigna casi todo.
2. **Peso del bien común vs individual** en la utilidad.
3. **Permiso de acumulación / impuesto redistributivo**.
4. **Libertad de romper/formar enlaces** (mercado de relaciones).

#### Puntos de vista a contrastar (escenarios del simulador)

| Escenario | Parámetros típicos | Pregunta que responde |
|-----------|--------------------|------------------------|
| Mercado libre extremo | \(s\approx0\), egoísmo alto, pocos impuestos | ¿Maximiza bienestar medio o crea oligarquía (hubs ricos)? |
| Estado fuerte / planificado | \(s\approx1\), redistribución alta | ¿Sube el mínimo de \(u\) a costa de diversidad/innovación (si la modelas)? |
| Mixto socialdemócrata | Impuesto + red de seguridad | ¿Mejor compromiso en Gini + \(u\) media? |
| Comunidad cooperativa | Alta cooperar + topología densa local | ¿Soporta “free riders”? |
| Autoritarismo de opinión | Censura / hubs de propaganda | ¿Minoría impone opinión? (pregunta de la ficha) |

**Lecturas cortas orientativas (no exhaustivas):**  
bienes públicos y free rider; externalidades; Gini; axiomas de Arrow a alto nivel (límites de “agregar preferencias”); mapa muy resumido liberalismo / libertarismo / socialismo / comunitarismo **en términos de parámetros**, no de historia.

---

### 1.8 ¿Cómo mediremos que el modelo “tiene sentido”?

“Tener sentido” ≠ “predecir España”. En fase sintética significa:

**A. Sanity checks (obligatorios)**

- Conservación o balance donde toque (p. ej. suma de riqueza si no hay emisión).
- Sin NaN / explosiones numéricas.
- Si nadie interactúa → estados casi constantes.
- Si grafo completo + DeGroot → opiniones convergen.
- Si un solo hub infecta con contagio alto → epidemia global.

**B. Métricas globales (elige 4–6)**

- \(\bar{u}\), mediana de \(u\), % bajo umbral de “infelicidad”
- Gini de riqueza / de \(u\)
- Polarización de opinión (varianza, bimodalidad)
- Cooperación media
- Modularidad / segregación
- Tiempo a equilibrio o a colapso

**C. Experimentos (diseño científico)**

- Barrido de un parámetro (p. ej. tasa de egoísmo) manteniendo el resto fijo.
- Comparar topologías con las mismas reglas.
- Condiciones de validez (frase clave de la reunión):  
  *“Bajo estas hipótesis, el escenario X mejora Y; fuera de ellas, no afirmamos nada.”*

**D. Más adelante (datos reales)**

- Calibración débil: reproducir órdenes de magnitud de desigualdad o respuestas de encuestas.
- Nunca afirmar causalidad política real solo con el toy model.

---

### 1.9 ¿Qué es un LLM y tiene sentido usarlo?

**Qué es (muy breve):** modelo que predice el siguiente token dado un contexto; “razona” de forma estadística, no con garantías. Lo controlas con el prompt, la temperatura y los ejemplos.

**Encaje en este TFG:**

| Uso | ¿Tiene sentido? |
|-----|-----------------|
| Decisión de cada agente cada tick | **No al inicio** (caro, lento, opaco, no reproducible) |
| Generar descripciones / narrativas de escenarios | Sí, auxiliar |
| Experimento controlado: 1 decisión difícil con personalidad | Sí, como **extensión** tras v1 estable |
| Sustituir la función de utilidad | Arriesgado para un TFG de redes |

**Conclusión:** domina reglas + grafos; deja el LLM como capítulo “trabajo futuro / piloto” salvo que los tutores lo pidan pronto.

---

### 1.10 Definiciones de felicidad: ¿cuáles y cuántas?

**Opciones conceptuales existentes:**

| Enfoque | Idea | Operacionalización típica |
|---------|------|---------------------------|
| Hedónico | Placer / afecto | Escala subjetiva 0–10 |
| Eudaimónico | Sentido, autonomía, relaciones | Índice multidimensional |
| Utilitarista | Maximizar suma/media de \(u\) | \(u_i\) escalar |
| Preferencias reveladas | Lo que eliges muestra qué valoras | Acciones → utilidad |
| Capabilidades (Sen) | Libertad real de hacer/ser | Vector de capacidades |
| Encuestas (WHR, ESS…) | Autoreporte | Targets de calibración futura |

**Para el TFG (recomendación pragmática):**

1. **Elige UNA definición operativa para el núcleo:**  
   \(u_i = \alpha_1 v_{i,\text{recursos}} + \alpha_2 v_{i,\text{relaciones}} + \alpha_3 v_{i,\text{autonomía}} - \alpha_4 \text{desigualdad_percibida}\)  
   (ajusta nombres; 3–4 términos bastan).
2. **Documenta** que es una *proxy*, no “la” felicidad filosófica.
3. Opcional: **2ª definición** en apéndice (p. ej. solo riqueza vs índice compuesto) y compara rankings de escenarios.
4. No inventes 10 métricas a la vez; inventar está bien si es **explícito y simple**.

---

## 2. Preguntas de investigación (de la ficha + reunión)

Formúlalas para que el simulador pueda **atacarlas**:

1. ¿Hasta qué punto un sistema de mercado libre promueve el bienestar agregado **bajo nuestras hipótesis**?
2. ¿Puede sostenerse una comunidad con una fracción de agentes que no promueven el bien común?
3. ¿Qué topologías permiten que una minoría imponga su opinión?
4. ¿Cómo afecta la arquitectura relacional (random vs hubs vs comunidades) a desigualdad y cooperación?
5. (Reunión) ¿Qué pasa en los extremos Estado≈0 vs Estado≈1 frente a un mixto?

---

## 3. Cosas que aún faltaban por plantear (checklist)

- [ ] **Alcance escrito en 1 página:** qué entra / qué no entra en el TFG.
- [ ] **Criterio de éxito del v0:** p. ej. “N agentes, T ticks, 3 topologías, 2 reglas, plots reproducibles”.
- [ ] **Unidades y escalas:** ¿tick = día? ¿riqueza en [0,1]?
- [ ] **Semillas RNG** y reproducibilidad.
- [ ] **Ética / límites:** el modelo no prescribe política real; es exploratorio.
- [ ] **Estructura de la memoria:** intro, estado del arte (ABM + redes + opinión), modelo, experimentos, discusión, conclusiones.
- [ ] **Comparación con trabajo relacionado:** Schelling, Axelrod, DeGroot, epidemic models, inequality ABMs.
- [ ] **Hipergrafos:** aparcar explícitamente a fase 2+ salvo que Oriol/Manuel lo pidan ya.
- [ ] **Calendario con hitos** hasta febrero (ver §4).
- [ ] **Formalización administrativa** del TFG (correo cuando abran convocatoria).
- [ ] **Nombre del repo + README** con cómo lanzar experimentos.
- [ ] **Plan B** si el tiempo aprieta: solo opinión+contagio O solo economía; no ambos a medias.

---

## 4. Hoja de ruta temporal (ordenada)

### Fase 0 — Alineación (ahora → próxima reunión)
- Este documento + prototipo mínimo enseñable.
- Lista de dudas a tutores (ver `02_hoja_ruta_prototipo.md`).
- Acordar: definición de \(u\), acciones del agente, métricas, stack.

### Fase 1 — Motor sintético (v0 → v1)
- Grafo sintético + tick + message passing + métricas + plots.
- 2–3 arquetipos, 3 topologías, barridos de 1–2 parámetros.
- **Sin datos reales. Sin LLM.**

### Fase 2 — Escenarios político-económicos
- Parámetro \(s\) (Estado) y reglas de redistribución / mercado.
- Responder 2–3 preguntas de la ficha con experimentos.
- Análisis de sensibilidad y “condiciones de validez”.

### Fase 3 — Robustez y narrativa científica
- Más métricas, casos límite, comparación de definiciones de \(u\).
- (Opcional) piloto LLM en decisión puntual.
- Redacción fuerte del estado del arte y discusión.

### Fase 4 — Datos reales (si hay tiempo)
- Censo / demografía sintética calibrada; encuestas de felicidad como target blando.
- Fitting de \(\mathbf{\alpha}\) o de mix de arquetipos.
- Dejar claro qué se calibra y qué sigue siendo supuesto.

### Fase 5 — Cierre
- Memoria, código limpio, figuras finales, defensa.
- Trabajo futuro: hipergrafos, capas múltiples, LLM, calibración fina.

**Ancla temporal (reunión):** meterse ya; septiembre ritmo alto; entrega orientativa febrero.

---

## 5. Arquitectura lógica del sistema (visión global)

```text
[Generador de red] --> [Estado de agentes]
                           |
                    [Política / entorno]
                           |
              +------------+------------+
              |   Message passing tick  |
              +------------+------------+
                           |
                    [Métricas + logs]
                           |
                      [Experimentos]
```

Capas de “vestido” del TFG (como en la reunión):

1. **Informática:** grafo + simulación (objetivo de aprendizaje sólido por sí mismo).  
2. **Social/económica:** escenarios y preguntas.  
3. **Datos:** calibración (opcional).  
4. **LLM:** extensión (opcional).

---

## 6. Entregables esperables del TFG

1. Código reproducible del simulador.  
2. Suite de experimentos + figuras.  
3. Memoria con modelo formal (ecuaciones/pseudocódigo) y límites.  
4. Respuestas matizadas a las preguntas de investigación (“bajo qué condiciones”).  
5. (Nice) Demo corta en defensa (1 escenario en vivo).

---

*Documento vivo: actualízalo tras cada reunión con tutores.*
