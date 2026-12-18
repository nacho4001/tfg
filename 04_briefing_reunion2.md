# Briefing — 2.ª reunión con tutores

**TFG:** Libre mercado, influencia y bien común: simulación de dinámicas socioeconómicas en redes complejas  
**Tutores:** Manuel Hernández · Oriol Pujol  
**Estudiante:** Nacho  
**Uso de este doc:** guion de 8–12 min + lista de decisiones a cerrar hoy.

---

## 0. ¿Me expliqué bien al pedir esto?

Sí. Pedías un documento que cubra:

1. Qué has hecho estas semanas (sobre todo teoría; v0 planteada, no implementada).  
2. Qué teoría has aprendido y por qué hace falta.  
3. Cómo se enfoca la **v0** (datos, agentes, dinámica) para que la entendáis tú y ellos.  
4. **Dudas a resolver** para alinear la v0 con lo que ellos quieren.  
5. Cómo llegar ahí (herramientas + conocimientos).  
6. Si falta algo más para la reunión y el trabajo hasta la siguiente.

Eso es exactamente lo que sigue.

---

## 1. Resumen honesto de lo hecho (desde la 1.ª reunión)

### Hecho

- Alineación con la ficha del proyecto y con lo acordado en la 1.ª reunión: **empezar sintético**, motor desde cero, datos reales y LLM más adelante.
- **Empapado de teoría** necesaria para diseñar (no solo leer por leer): grafos, ABM, message passing, cooperación/dilema del prisionero, métricas (Gini, %C), Schelling como ejemplo de emergencia.
- Documentación de trabajo propia: hoja de ruta del TFG, plan de prototipo, glosario de conceptos, briefing de la 1.ª reunión.
- **Mini ABM de aprendizaje** (`mini_abm_punto4.py`): 20 agentes en anillo, C/D, payoffs a vecinos, métricas %C / riqueza media / Gini. Sirve para interiorizar el bucle; **no es la v0**.

### No hecho (importante ser claro)

- **La v0 del TFG aún no está programada** (no hay grafo NetworkX + experimentos + plots del prototipo oficial).
- No hay todavía calibración con datos reales (correcto: estaba aparcado a propósito).
- No hay UI/dashboard (tampoco era prioritario).

### Mensaje para tutores (1 frase)

> He invertido el tiempo en entender el marco (redes + multiagente + bien común) y en acotar una v0 concreta; hoy quiero validar ese diseño con vosotros y salir con decisiones cerradas para implementarla ya.

---

## 2. Teoría aprendida (y por qué es necesaria)

### 2.1 Piezas del ABM (simulación multiagente)

| Concepto | Idea | Para el TFG |
|----------|------|-------------|
| **Agente** | Entidad que observa, decide y actúa | Persona = nodo |
| **Estado** | Variables del agente en un instante (\(w\), \(\alpha\), \(u\)) | Lo que evoluciona |
| **Entorno** | Grafo + reglas del escenario | Con quién interactúa; impuestos/Estado más adelante |
| **Tick** | Paso discreto de tiempo | Bucle síncrono |
| **Local → emergente** | Reglas por nodo; patrones globales medidos | %C, Gini, \(\bar{u}\) |

Sin esto no se diseña un simulador coherente.

### 2.2 Grafos / redes

- Nodo, arista, grado; dirigido vs no dirigido.
- Topologías sintéticas: aleatoria (ER), *scale-free* (BA, hubs), *small-world*.
- En el TFG la “arquitectura relacional” **es** la topología: cambia resultados sin cambiar las reglas locales.

### 2.3 Message passing

Cada tick, información o efectos se propagan a **vecinos** y se actualiza el estado.  
Analogía pedagógica: epidemias en red.  
En la v0 propuesta: el “mensaje” son **payoffs** (coste/beneficio de cooperar).

### 2.4 Cooperación y bien común

- **Prisoner’s dilemma / bien público:** tensión entre interés individual (D) y colectivo (C).
- Enlaza con la pregunta de la ficha: *¿subsisten comunidades con quien no promueve el bien común?*
- **Schelling:** ejemplo clásico de emergencia (segregación); **no** es el núcleo del modelo, solo pedagogía / posible extensión (homofilia).

### 2.5 Métricas

- **%C:** fracción que coopero en el tick.
- **Gini:** desigualdad de riqueza (0 = igualdad; →1 = muy desigual).
- **Utilidad / “felicidad” \(u\):** *proxy* operativa (no filosofía completa al inicio).

### 2.6 Validación (idea de la 1.ª reunión)

No “demostrar la política real”, sino **condiciones de validez**: *bajo estas hipótesis y parámetros, observamos X*.

---

## 3. La v0 propuesta (para que la entendáis)

> Estado: **diseñada y documentada; pendiente de implementar** tras validación hoy.

### 3.1 Enfoque

- Entorno **100 % sintético** (sin censo ni encuestas).
- Motor **desde cero** (bucle y reglas propias); NetworkX para generar grafos y métricas/viz.
- Núcleo: **cooperación en red** (C/D) + riqueza + utilidad simple.
- Visualización v0: **plots Matplotlib** (no app interactiva todavía).
- Fuera de v0: LLM, hipergrafos, datos reales, UI tipo Streamlit.

### 3.2 “Datos”

No hay dataset externo. Los “datos” se **generan**:

| Elemento | Cómo se crea |
|----------|----------------|
| Red | Generadores sintéticos (p. ej. ER + BA) |
| Agentes | \(N\) nodos con estado inicial aleatorio / por arquetipo |
| Semilla RNG | Fija → experimento reproducible |
| Salida | CSV de métricas por tick + figuras PNG |

### 3.3 Agentes

Cada nodo:

- `id`
- `w` — riqueza  
- `alpha` (altruism) — arquetipo egoísta / mixto / cooperador  
- `u` — utilidad/felicidad (proxy)  
- acción por tick: **C** o **D**

Propuesta de utilidad (a validar):

\[
u_i = (1-\alpha_i)\, w_i + \alpha_i\, \bar{w}_{\mathrm{vecinos}(i)}
\]

(primer commit puede omitir términos extra de desigualdad local)

### 3.4 Qué ocurre en un tick

```text
1. Cada agente decide C o D (regla local: umbral o greedy sobre u)
2. Se aplican efectos en el grafo (message passing de payoffs):
   - C: paga coste; vecinos reciben beneficio
   - D: gana algo egoísta / no aporta
3. Se actualiza w y se recalcula u
4. Se registran métricas globales: %C, Gini(w), media(u)
```

Tras \(T\) ticks → plots y comparación de escenarios (p. ej. distinta topología o distinto % de egoístas).

### 3.5 Qué pregunta responde ya la v0

*¿Cómo afectan la topología de la red y la fracción de agentes poco cooperativos a la cooperación agregada, la desigualdad y la utilidad media?*

Eso es un primer paso hacia las preguntas de la ficha (bien común, arquitectura relacional); mercado libre vs Estado y opinión/influencia entran en capas siguientes.

### 3.6 Criterio de “v0 lista” (para la siguiente reunión)

- [ ] Corre con un comando + semilla.  
- [ ] ≥ 2 topologías.  
- [ ] ≥ 1 barrido de parámetro (p. ej. % egoístas).  
- [ ] 3 plots + definición escrita de \(u\).  
- [ ] Sabes explicar message passing en una frase.

### 3.7 Puente desde el mini-ejercicio

El `mini_abm_punto4.py` ya muestra el bucle en un **anillo**. La v0 sustituye el anillo por **grafos NetworkX**, mejora la decisión/utilidad y añade experimentos + plots.

---

## 4. Dudas a resolver HOY (priorizadas)

Marca con ellos: sí / no / alternativa. Las ★ bloquean implementar.

### Alcance ★

1. ¿Validáis acotar la v0 a **cooperación C/D en grafo** + riqueza + \(u\) simple, **sin** opinión ni LLM?  
2. ¿Hipergrafos son visión a largo plazo o requisito cercano?  
3. ¿Bastan **2 preguntas** bien respondidas en el TFG o hay que atacar todas las de la ficha?

### Modelo ★

4. ¿Os vale la \(u = (1-\alpha)w + \alpha\bar{w}_{vecinos}\) como proxy inicial de “felicidad”?  
5. ¿Decisión por **umbral** de \(\alpha\) al principio, o preferís **greedy** sobre \(u\) desde el día 1?  
6. ¿NetworkX para generar grafos os parece compatible con “hacer el motor desde cero”?

### Escenarios / economía

7. ¿El parámetro de **redistribución / Estado \(s\)** entra en v0 o en v1?  
8. ¿Hay un paper o modelo de referencia que debamos seguir como base?

### Evaluación

9. ¿Qué consideráis evidencia suficiente en fase sintética? (sanity + sensibilidad vs reproducir un resultado clásico)  
10. ¿Cadencia de reuniones y entregable intermedio (demo + 1–2 páginas)?

### Organización

11. Confirmación tutores / formalización cuando abra el proceso.  
12. Fecha orientativa de la **siguiente** reunión con v0 enseñable.

---

## 5. Cómo llegar a la v0 que ellos quieran

### 5.1 Herramientas

| Herramienta | Uso |
|-------------|-----|
| Python 3.11+ | Lenguaje |
| NetworkX | Generar grafos + vecinos + viz básica |
| NumPy | Estado vectorial |
| Matplotlib | Plots de métricas |
| Git | Versionado |
| Terminal (`py script.py`) | Ejecución reproducible |

*No necesarios en v0:* Streamlit, LLM APIs, bases de datos, datos INE.

### 5.2 Conocimientos a consolidar al implementar

- NetworkX básico (ER, BA, neighbors, degree).  
- Bucle síncrono y payoffs.  
- Gini + logging CSV.  
- Diseño de 1–2 experimentos (cambiar **un** parámetro).  
- Escribir en ½ página: hipótesis, métricas, límites del modelo.

### 5.3 Plan hasta la siguiente reunión (propuesta)

| Semana | Entregable |
|--------|------------|
| 1 | Repo + grafo ER/BA + agentes en nodos + 1 tick de payoffs |
| 2 | Bucle T ticks + CSV + 3 plots |
| 3 | 2 experimentos + nota `modelo_v0.md` + demo de 5 min |

Ajustar según lo que cierren hoy en la §4.

---

## 6. ¿Falta algo más para esta reunión / la siguiente?

Sí — conviene cubrir explícitamente (si el tiempo da):

1. **Contrato de alcance v0** (qué entra / qué no) firmado verbalmente.  
2. **Definición operativa de felicidad** (aunque sea provisional).  
3. **Una pregunta de investigación** para los próximos 3–4 semanas.  
4. **Expectativa de ritmo** (horas/semana) y canal de dudas (correo).  
5. **Qué enseñar en la 3.ª reunión** (demo viva vs solo figuras).  
6. Honestidad: teoría hecha, código de aprendizaje sí, **v0 TFG aún no** → pedir validación para no implementar en dirección equivocada.

### Guion sugerido (10 min)

1. (1') Contexto y honestidad de avance.  
2. (3') Teoría clave en 5 viñetas (ABM, grafo, message passing, C/D, métricas).  
3. (3') Diseño v0 (agentes, tick, qué medimos, qué queda fuera).  
4. (3') Preguntas ★ de la §4 + acuerdo de siguiente hito.

### Materiales que puedes abrir si hace falta

- `01_hoja_ruta_tfg.md` — visión larga  
- `02_hoja_ruta_prototipo.md` — detalle v0  
- `03_glosario_preguntas.md` — conceptos  
- `mini_abm_punto4.py` — demo de 20 s del bucle aprendido  

---

## 7. Cierre: lo que quieres llevarte hoy

- [ ] Visto bueno (o correcciones) al enfoque v0.  
- [ ] Respuestas a dudas ★.  
- [ ] Lista corta de cambios al diseño.  
- [ ] Fecha / objetivo de la siguiente reunión.  

**Frase final posible:**  
*Si validáis este marco, la siguiente reunión la traigo con el motor en grafo, plots y al menos un barrido de parámetro.*
