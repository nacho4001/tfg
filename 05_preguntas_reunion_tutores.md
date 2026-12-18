# Preguntas para la reunión con tutores (+ posibles respuestas)

**Contexto actual:** ya hay v0 (cooperación C/D en grafos ER/BA), experimento 1 con resultados, inicio de memoria.  
**Objetivo de la reunión:** validar dirección, cerrar alcance del siguiente hito y salir con tareas claras.

Cómo usar esto: pregunta en voz alta → anota la opción que elijan → marca la implicación.

---

## Predicción (según la 1.ª reunión) — no es garantía

En julio insistieron en: **sintético primero**, **capas**, **definir felicidad**, **motor propio**, **pregunta política simple** (mercado vs Estado), **datos reales y LLM después**, **condiciones de validez**. Con eso, lo más probable:

| Pregunta | Lo que **probablemente** digan | Confianza |
|----------|--------------------------------|-----------|
| ¿V0 C/D + grafo OK? | **Sí como núcleo/nivel 1**, pero dirán que aún es muy rígido | Alta |
| ¿Umbral vs greedy? | Umbral **vale para empezar**; querrán **decisión más rica** (greedy, ruido, “no tan determinista”) | Alta |
| BA: Gini y u altos | Interesante, **pero mirad si es artefacto** del payoff por vecino | Media-alta |
| Preguntas de la ficha | **No hace falta las 4 a fondo.** Bien común + arquitectura ahora; mercado/Estado siguiente; opinión después | Alta |
| Hipergrafos | **Visión**, no el próximo sprint | Alta |
| Datos reales | **Más adelante**, cuando el toy model aguante | Alta |
| LLM | **Después**, “eso ya lo adaptaremos” | Alta |
| Fórmula de \(u\) | **OK provisional**; insistirán en **documentar que es una definición elegida** | Alta |
| Parámetro Estado \(s\) | Encaja con lo que contaron; **siguiente capa**, no sustituye el núcleo | Alta |
| “¿Tiene sentido?” | Sanity + *bajo qué condiciones*; no prescribir política | Alta |
| NetworkX | Compatible si **el bucle y las reglas son tuyos** | Media |
| Siguiente hito | Más **dinamismo en decisiones** y/o palanca **Estado/mercado**; no 4 cosas a la vez | Media |

**Riesgo realista:** les gusta el arranque, pero te dirán que el %C “no emerge” (copia arquetipos) y que hay que **mover el modelo un escalón**.

---

## ¿Hay que ajustar algo? (recomendación tuya, antes o justo después)

Ajustes **pequeños y honestos** — no rehacer la v0:

1. **Dilo tú antes de que te lo digan:** “Con umbral, %C ≈ 1 − fracción egoísta; es un *baseline controlado*, no emergencia de cooperación.”  
2. **Payoffs:** menciona que \(b\) por vecino favorece hubs; ofrece probar \(b/\mathrm{grado}\).  
3. **No prometas** hipergrafos, INE ni LLM para la siguiente entrega.  
4. **Propón un solo siguiente paso** (elige uno y pregunta si van):  
   - **A)** decisión greedy + ruido, o  
   - **B)** parámetro de redistribución \(s\) (mercado vs Estado).  
5. **Memoria:** deja \(u\) como proxy explícito; no vendas “felicidad verdadera”.  
6. **NetworkX:** si preguntan “¿desde cero?”, responde: motor y reglas propios; NetworkX = generar topología y vecinos.

No hace falta reescribir el experimento 1: es válido como **control**. Lo que sí hay que ajustar es **el discurso** y **el hito siguiente**.

---

## A. Validación de lo ya hecho (abre con esto)

### A1. ¿Os parece bien el núcleo de la v0 (C/D + riqueza + utilidad simple en grafo sintético)?

| Posible respuesta | Qué implica para ti |
|-------------------|---------------------|
| **Sí, seguid por aquí** | Consolida código, más experimentos, escribe estado del arte alrededor de games-on-networks |
| **Sí, pero añadid X ya** (opinión / Estado / datos) | Incorpora X en v0.1; no abras 3 frentes a la vez |
| **Demasiado simple / cambiad el juego** | Pedir **qué** cambiar (payoffs, decisión greedy, otro dilema) y un paper de referencia |
| **El foco debería ser influencia/opinión, no cooperación** | Reorientar: capa DeGroot/voter; aparcar economía un poco |

### A2. ¿La decisión por umbral (α > 0.5 → C) os vale como baseline, o preferís greedy desde ya?

| Posible respuesta | Implicación |
|-------------------|-------------|
| **Umbral OK como control** | Mantén umbral + añade 1 experimento greedy para contrastar |
| **Pasad a greedy / con ruido** | Prioriza `--decision greedy` y ε-greedy; %C dejará de “copiar” la composición |
| **Hace falta aprendizaje (RL)** | Aparcar a fase posterior salvo que insistan; es más trabajo |

### A3. ¿Cómo interpretamos que en BA suba Gini y también u_mean respecto a ER?

| Posible respuesta | Implicación |
|-------------------|-------------|
| **Buen hallazgo; profundizad** | Análisis por grado/hubs; figura “riqueza vs grado” |
| **Cuidado: artefacto de payoffs** | Revisar si `benefit` por vecino “infla” hubs; probar beneficio **/grado** |
| **No le deis mucha importancia aún** | Mencionar en memoria como observación preliminar |

---

## B. Alcance del TFG (lo más importante)

### B1. De las 4 preguntas de la ficha, ¿cuáles son obligatorias este curso?

1. Mercado libre y bienestar  
2. Bien común con free-riders  
3. Minoría que impone opinión  
4. Arquitectura relacional  

| Posible respuesta | Implicación |
|-------------------|-------------|
| **2 y 4 bastan** | Tu v0 ya apunta ahí; refuerza experimentos |
| **Hay que meter 3 (opinión)** | Planificar v1 de opinión en la misma red |
| **Las 4** | Pedir priorización realista + qué queda en “trabajo futuro” |
| **Reformulad las preguntas** | Anotar la nueva redacción literalmente |

### B2. ¿Hipergrafos son requisito o visión a largo plazo?

| Respuesta | Implicación |
|-----------|-------------|
| **Largo plazo / futuro** | Una frase en memoria; no implementar |
| **Queremos al menos un piloto** | Modelo mínimo de grupos (familia/empresa) al final |
| **Obligatorio** | Pedir paper/ejemplo concreto y tiempo extra |

### B3. ¿Datos reales (censo/encuestas) este año o solo sintético?

| Respuesta | Implicación |
|-----------|-------------|
| **Solo sintético** | Calibración = trabajo futuro |
| **Nice-to-have si da tiempo** | Dejar 2–3 semanas al final |
| **Obligatorio** | Empezar pronto a acotar dataset (INE / WHR / similar) |

### B4. ¿LLM entra en el núcleo, en extensión, o fuera?

| Respuesta | Implicación |
|-----------|-------------|
| **Fuera / futuro** | No gastes tiempo |
| **Extensión opcional** | 1 piloto pequeño al final |
| **Queremos verlo** | Acotar: 1 decisión puntual, no cada tick |

---

## C. Modelo (felicidad, economía, Estado)

### C1. ¿Validáis la utilidad \(u=(1-\alpha)w+\alpha\bar{w}_{vecinos}\) como proxy de felicidad?

| Respuesta | Implicación |
|-----------|-------------|
| **Sí, documentad límites** | Sigue; sección “proxy, no definición filosófica” |
| **Añadid más dimensiones** | Vector corto (salud, estatus…); no pases de 3–4 |
| **Usad definición de encuesta X** | Investigar WHR/ESS y mapear a \(u\) |
| **Cambián la fórmula** | Pedir la fórmula o criterios que quieren |

### C2. ¿El “mercado libre vs Estado” lo modelamos con un parámetro de redistribución \(s\)?

| Respuesta | Implicación |
|-----------|-------------|
| **Sí, \(s\) basta para v1** | Impuesto global → redistribuir; barrido \(s\in[0,1]\) |
| **Queremos mercado de bienes explícito** | Mucho más trabajo; pedir alcance mínimo |
| **Dejadlo para discusión teórica** | Sin implementar; solo narrativa |

### C3. ¿Payoff actual (C paga \(c\), cada vecino recibe \(b\)) os parece bien o preferís \(b/\mathrm{grado}\)?

| Respuesta | Implicación |
|-----------|-------------|
| **\(b\) fijo OK** | Mantener; mencionar sesgo en hubs |
| **Normalizad por grado** | Cambio fácil en `apply_payoffs`; re-correr exp. 1 |
| **Usad matriz de payoffs de un paper** | Pedir referencia |

---

## D. Método, evaluación y memoria

### D1. ¿Qué consideráis “el modelo tiene sentido” en fase sintética?

| Respuesta | Implicación |
|-----------|-------------|
| **Sanity + sensibilidad** | Barridos de \(c,b,f\); seeds; sin NaN |
| **Reproducir un resultado clásico** | Elegir 1 (p. ej. cooperación vs clustering) y citarlo |
| **Comparar con datos reales** | Empuja calibración |

### D2. ¿Formato de entregables intermedios?

| Respuesta | Implicación |
|-----------|-------------|
| **Demo + 1–2 páginas** | Prepara guion de 5 min + plots |
| **Solo código en repo** | Ordena README y commits |
| **Capítulos de memoria** | Prioriza estado del arte + modelo formal |

### D3. ¿Hay papers o modelos de referencia que debamos seguir sí o sí?

*(Pregunta abierta — anota títulos/autores que digan.)*

Posibles respuestas típicas: games on networks, public goods on networks, DeGroot, Axelrod, Jackson…

---

## E. Organización y siguiente hito

### E1. ¿Qué queréis ver en la próxima reunión?

| Respuesta típica | Tu compromiso sugerido |
|------------------|------------------------|
| Más experimentos | Barrido \(c/b\) + greedy + figura hubs |
| Capa de opinión | Prototipo DeGroot mínimo |
| Parámetro Estado \(s\) | v1 redistribución |
| Memoria escrita | Intro + modelo + exp.1 limpios |
| Todo lo anterior | Pedir **una** prioridad #1 |

### E2. ¿Cadencia de reuniones y canal de dudas?

Anota: cada X semanas / correo / Teams…

### E3. ¿Confirmamos tutoría y pasos de formalización del TFG?

Sí/no + qué correo enviar cuando abra convocatoria.

---

## F. Preguntas “por si queda tiempo” (técnicas / formación)

1. ¿Nivel de formalismo matemático esperado en la memoria (ecuaciones vs pseudocódigo)?  
2. ¿NetworkX os parece compatible con “implementar desde cero”?  
3. ¿Queréis visualización solo con Matplotlib o más adelante dashboard?  
4. ¿Algún refuerzo de mates (grafos, probabilidad) que debáis cubrir ya?  
5. ¿Límite orientativo de páginas / peso de la parte experimental vs teórica?

---

## Guion rápido (10–12 min)

1. (2') Qué hay: v0 + exp.1 (BA vs ER, free-riders).  
2. (2') Limitación: umbral ⇒ %C ≈ composición.  
3. (5') Preguntas B1, B3, C1, C2, E1.  
4. (2') Cerrar: prioridad #1 hasta la siguiente reunión + fecha.

---

## Plantilla para apuntar en la reunión

| # | Pregunta | Respuesta de tutores | Acción mía |
|---|----------|----------------------|------------|
| B1 | Preguntas obligatorias | | |
| B3 | Datos reales | | |
| C1 | Fórmula de \(u\) | | |
| C2 | Parámetro Estado | | |
| E1 | Siguiente hito | | |
| A3 | BA: Gini y u altos | | |
