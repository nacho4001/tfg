# Glosario / preguntas de conocimiento (TFG)

Documento vivo: cada pregunta que me hagas se añade aquí con la respuesta.

---

## 0b. ¿Qué es una topología de red? ¿ER y BA? ¿Qué es utilidad?

### Topología

En tu TFG, **topología** = **cómo está cableada** la red de agentes: quién está conectado con quién.

No es el dibujo bonito; es la **estructura de vecinos**. La misma regla “cooperar cuesta y beneficia a vecinos” puede dar resultados distintos si la red es aleatoria o tiene hubs.

Analogía: mismas personas y mismas normas, pero en un pueblo donde todos se conocen un poco vs una red con 2–3 influencers muy conectados.

### Tipos que usamos en la v0

| Código | Nombre | Idea intuitiva | Qué implica |
|--------|--------|----------------|-------------|
| **`er`** | Erdős–Rényi | Enlaces **al azar** (cada pareja se conecta con probabilidad \(p\)) | Grados parecidos; pocos “famosos” |
| **`ba`** | Barabási–Albert | Los nuevos se enganchan a quien ya tiene muchos enlaces (**preferential attachment**) | Aparecen **hubs** (nodos muy conectados) |

También existen otras (small-world, comunidades…) que aún no usamos en el experimento 1.

**Por qué las comparamos:** preguntamos si la *arquitectura* cambia desigualdad y bienestar aunque las reglas C/D sean iguales. En tus resultados, BA suele tener **más Gini** (y a menudo más utilidad media) que ER.

### Utilidad \(u\)

**Utilidad** = número que resume “cómo de bien estoy” **según el modelo**. En el TFG es un *proxy* de felicidad/bienestar, no la felicidad filosófica real.

En la v0:

\[
u_i = (1-\alpha_i)\, w_i + \alpha_i\, \bar{w}_{\text{vecinos}}
\]

- Si soy **egoísta** (\(\alpha\) bajo): me importa sobre todo mi riqueza \(w_i\).  
- Si soy **cooperador** (\(\alpha\) alto): me importa más la riqueza media de mis vecinos.

**Utilidad media** (`u_mean`) = promedio de todas las \(u_i\). Sirve para comparar escenarios (“¿este mundo deja a la gente mejor, *según esta fórmula*?”).

No confundir:

| Término | Qué es |
|---------|--------|
| Riqueza \(w\) | Recurso del agente |
| Utilidad \(u\) | Valoración mezclando \(w\) propia y la de vecinos |
| Felicidad (en la memoria) | Concepto amplio; nosotros usamos \(u\) como aproximación operativa |

---

## 0. ¿Qué es ABM?

**ABM** = *Agent-Based Model* (en español: **modelo / simulación multiagente** o basado en agentes).

Es una forma de simular un sistema complejo creando muchos **agentes** (individuos, empresas, etc.) que:

1. tienen un **estado** (riqueza, opinión…),  
2. siguen **reglas locales** (qué hacen según lo que ven),  
3. interactúan en un **entorno** (en tu TFG: un **grafo**),  
4. y al repetir eso en el tiempo (**ticks**) aparecen patrones **emergentes** globales (% cooperación, desigualdad, etc.).

**No** es una sola fórmula para toda la sociedad: es “muchas piezas simples → comportamiento del conjunto”.

En tu proyecto: cada persona = agente/nodo; cooperar o no = regla local; Gini y %C = emergente. Eso es un ABM.

---

## 1. ¿Qué es un grafo dirigido?

Un **grafo dirigido** (o *digrafo*) es un grafo en el que las conexiones tienen **sentido**: van de un nodo a otro, no son simétricas por defecto.

- Se escribe \(G = (V, E)\), donde \(V\) son los **nodos** (vértices) y \(E\) son las **aristas dirigidas** (arcos).
- Una arista \((i \rightarrow j)\) significa: “hay un enlace **de** \(i\) **hacia** \(j\)”.
- Eso **no implica** automáticamente que exista \(j \rightarrow i\). Si existen las dos, hay un enlace en ambos sentidos (como dos calles de un solo sentido que forman ida y vuelta, o una relación mutua).

### Ejemplo intuitivo

- **No dirigido:** “A y B son amigos” → la relación es la misma en los dos sentidos.
- **Dirigido:** “A sigue a B en una red social” → A ve lo de B; B puede no seguir a A.

En tu TFG encaja con **influencia**: “A escucha / se deja influir por B” no es lo mismo que al revés.

### Contra el grafo no dirigido

| | No dirigido | Dirigido |
|--|-------------|----------|
| Enlace | \(\{i,j\}\) sin orden | \((i \rightarrow j)\) con orden |
| Vecinos | Simétricos | Hay *salientes* (a quién apunto) y *entrantes* (quién me apunta) |
| Uso típico | Amistad, contigüidad | Influencia, citas, flujos, “quién paga a quién” |

### En el prototipo

Para el **v0** suele bastar un grafo **no dirigido** (“interactúo con”). El dirigido entra cuando modeles **influencia asimétrica** u opinión (message passing en un solo sentido).

---

## 2. ¿Cómo aprendo: Agente, estado, entorno, tick/ronda, reglas locales → emergente global?

Eso es el vocabulario de una **simulación multiagente** (Agent-Based Model, ABM). No hace falta un curso entero: primero entiende las 5 piezas, luego las tocas en un ejemplo mínimo en Python.

### 2.1 Qué significa cada pieza (mapa mental)

| Concepto | Definición corta | En tu TFG |
|----------|------------------|-----------|
| **Agente** | Entidad que decide y actúa con reglas propias | Una “persona” = nodo del grafo |
| **Estado** | Variables que describen al agente *ahora* | \(w\) (riqueza), \(\alpha\) (altruismo), \(u\) (felicidad), última acción C/D |
| **Entorno** | Todo lo que no es el agente pero le afecta | El **grafo** (vecinos), reglas globales (impuestos, \(s\)), parámetros del escenario |
| **Tick / ronda** | Un paso discreto de tiempo de la simulación | “Día” abstracto: todos deciden → se aplican efectos → se actualiza estado |
| **Reglas locales** | Lo que hace *un* agente mirando solo su info (estado + vecinos) | “Si me conviene, coopero” |
| **Emergente global** | Patrón del *conjunto* que no programaste nodo a nodo | Gini sube, cooperación colapsa, polarización, etc. |

Frase que debes poder decir en voz alta:

> “Cada tick, cada agente aplica reglas locales usando su estado y el entorno (vecinos); al repetir eso, aparecen métricas globales emergentes.”

### 2.2 Cómo aprenderlo (ruta práctica, 2–4 días)

**Paso A — Intuición (30–60 min)**  
Mira *un* ejemplo clásico de emergencia (elige uno):

- **Schelling** (segregación): regla local “si pocos vecinos son como yo, me muevo” → barrios separados sin planificarlos.
- **Juego de la vida (Conway)** — aún más simple: celdas on/off; patrones globales.
- **Prisoner’s dilemma repetido** o bien público: egoísmo local → (a veces) tragedia global.

No memorices el paper: quédate con *regla local → patrón global*.

**Paso B — Pseudocódigo (15 min)**  
Escribe esto a mano hasta que te salga sin mirar:

```text
inicializar agentes + entorno (grafo)
para tick = 1..T:
    para cada agente i:          # reglas locales
        observar estado_i y vecinos
        elegir acción
    aplicar todas las acciones    # actualizar entorno/estados
    calcular métricas globales   # emergente
```

**Paso C — Mini programa (2–4 h)** — el aprendizaje de verdad  
Sin NetworkX aún si quieres: 10 agentes, “vecinos” = lista fija.

1. Cada agente tiene `wealth` y `altruism`.  
2. Cada tick elige C o D con una regla if/else.  
3. Actualizas wealth.  
4. Imprimes media de wealth y % que cooperó.

Cuando eso corre, **ya entiendes** agente/estado/entorno/tick/emergente. Luego sustituyes las listas por un grafo.

**Paso D — Conectar con tu v0 (1 h)**  
Abre `02_hoja_ruta_prototipo.md` y etiqueta en voz alta:

- ¿Qué campos son **estado**?
- ¿Qué es el **entorno**?
- ¿Dónde está el **tick**?
- ¿Qué plot es **emergente**? (u media, Gini, % C)

### 2.3 Errores típicos (para no liarte)

- Creer que “emergente” = misterioso: es solo **estadística / patrón del sistema** tras muchas interacciones.
- Meter inteligencia global en cada agente (“el agente sabe el Gini mundial”) demasiado pronto: en v0, mira sobre todo **vecinos**.
- Confundir **estado** (del agente) con **métrica** (del sistema). El Gini no vive dentro del agente; se calcula fuera.
- Un tick no tiene que ser “realista en minutos”; es un **paso de actualización**.

### 2.4 Recursos concretos (cortos)

1. Cualquier vídeo/tutorial “What is agent-based modeling?” (15–20 min).  
2. Demo interactiva de **Schelling** (busca “Schelling segregation model interactive”) — 10 min jugando con el umbral.  
3. Documentación/tutorial corto de un ABM en Python (Mesa solo para *leer* la idea de `step()`; **no hace falta usarlo** en tu TFG si montas el bucle tú).  
4. Tu propio `simulate.py` del prototipo: es el mejor apunte.

### 2.5 Criterio de “ya me lo sé”

Sabes esta sección cuando puedes:

1. Definir las 5 palabras sin leer.  
2. Señalarlas en tu código.  
3. Explicar un resultado: “con más egoístas, la cooperación media baja” como efecto **emergente** de reglas locales, no porque lo hardcodeaste en un `if gini > …`.

### 2.6 Mini-ejercicio (recomendado hoy)

En papel o en 20 líneas de Python:

- 20 agentes; cada uno coopera si `altruism > 0.5`.  
- Cada cooperador reparte +1 entre “vecinos” (por ahora: los dos índices adyacentes en una lista circular).  
- 50 ticks.  
- ¿Qué pasa a la riqueza media si pasas de 10% a 90% altruistas?

Eso es todo el curso, en pequeño.

---

## 3. Punto 1 del aprendizaje ABM: las 5 piezas (en detalle)

Objetivo: que puedas explicar cada una con un ejemplo de *tu* simulación, sin mirar apuntes.

### 3.1 Agente

**Qué es:** una entidad que, en cada tick, puede **observar**, **decidir** y **actuar** según reglas.

**Qué no es:** el grafo entero, ni una métrica global (Gini), ni el “gobierno” (eso es parte del entorno/reglas globales).

**En tu TFG:** cada persona/nodo.  
Ejemplo mínimo de código mental:

```text
Agente i:
  - puede ver: su riqueza, su altruismo, la riqueza de sus vecinos
  - decide: Cooperar o No cooperar
  - actúa: se aplican los efectos de esa decisión
```

Si mañana añades empresas o barrios como nodos, también serían agentes (u otro tipo de agente). Al inicio: **solo personas**.

---

### 3.2 Estado

**Qué es:** el conjunto de variables que describen al agente **en este instante**. Cambia con el tiempo.

**Ejemplos de estado en v0:**

| Variable | ¿Estado del agente? | ¿Por qué? |
|----------|---------------------|-----------|
| `wealth` \(w\) | Sí | Le pertenece y cambia |
| `altruism` \(\alpha\) | Sí (si es fijo, es estado “casi constante”) | Define cómo decide |
| `happiness` \(u\) | Sí | Se recalcula cada tick |
| `last_action` (C/D) | Sí (opcional) | Útil para logs |
| Gini global | **No** | Es del sistema, no del agente |
| Número de ticks | **No** | Reloj de la simulación |

**Truco:** si lo guardarías en un `dataclass Agent`, es estado (o parámetro del agente). Si lo calculas al final mirando *todos* los agentes, suele ser **métrica**, no estado.

---

### 3.3 Entorno

**Qué es:** todo lo que condiciona al agente pero **no es él mismo**.

En tu proyecto el entorno incluye:

1. **El grafo** — quiénes son tus vecinos (con quién interactúas).  
2. **Las reglas del escenario** — p. ej. “cooperar cuesta \(c\)”, “no hay impuestos” (mercado libre), o un parámetro \(s\) de redistribución más adelante.  
3. **A veces información observable** — p. ej. solo ves vecinos, no el mundo entero.

**Analogía:** tú (agente) en una ciudad (grafo de contactos) con leyes (reglas globales). Tú no eres la ciudad ni las leyes; las usas para decidir.

**Importante para el v0:** el entorno que “siente” el agente debería ser sobre todo **local** (vecinos), no “conozco el Gini de los 200 agentes”, salvo que lo decidas a propósito después.

---

### 3.4 Tick / ronda

**Qué es:** un **paso discreto** de la simulación. No tiene que equivaler a un minuto real; es “una ronda de actualización”.

**Qué ocurre en un tick típico (orden recomendado):**

```text
1. Observación: cada agente mira su estado + entorno local
2. Decisión:   cada agente elige acción (aún sin aplicar efectos)
3. Resolución:  se aplican todas las acciones (message passing / payoffs)
4. Update:      se recalcula u (y lo que toque)
5. Métricas:    se registran medias, Gini, % cooperación
```

**Síncrono vs asíncrono:**

- **Síncrono (recomendado al inicio):** todos deciden con el estado del tick \(t\), luego se actualiza a \(t+1\). Más fácil de razonar.  
- **Asíncrono:** un agente actúa y el estado cambia antes de que actúe el siguiente. Más “realista” a veces, más lío al depurar.

---

### 3.5 Reglas locales → emergente global

**Regla local:** instrucción que usa solo información del agente (y como mucho de sus vecinos).  
Ejemplo: *“Si mi altruismo > 0.5, coopero; si no, no.”*  
Otro: *“Elijo la acción que más sube mi \(u\) estimada.”*

**Emergente global:** un patrón del **conjunto** que **no escribiste** como orden directa a la sociedad.  
Ejemplos:

- “Con muchos egoístas, la cooperación media cae.”  
- “En redes con hubs, la desigualdad de riqueza crece más.”  
- “El sistema se polariza en dos grupos.”

Tú no programas `if muchos_egoistas: sociedad.fracasar()`.  
Programas reglas locales; al simular, **mides** lo global y descubres el patrón.

| Nivel | Ejemplo | ¿Lo programas? |
|-------|---------|----------------|
| Local | Agente \(i\) elige C o D | Sí |
| Global emergente | Curva de %C a lo largo del tiempo | No como regla; sí como **métrica** |

---

### 3.6 Las 5 piezas juntas (una frase del v0)

> En cada **tick**, cada **agente** mira su **estado** y su **entorno** (vecinos del grafo), aplica una **regla local** (C o D), y al cabo de muchas rondas observamos fenómenos **emergentes** (felicidad media, Gini, cooperación).

### 3.7 Autotest (punto 1 superado si aciertas)

Responde mentalmente:

1. ¿El grafo es agente, estado o entorno? → **Entorno** (estructura de interacción).  
2. ¿La riqueza \(w_i\)? → **Estado**.  
3. ¿El Gini? → **Métrica global** (emergente / agregada), no estado del agente.  
4. ¿“Cooperar si \(\alpha > 0.5\)”? → **Regla local**.  
5. ¿“La cooperación colapsa al 10%”? → **Emergente global** (resultado).

Cuando esto te salga inmediato, el punto 1 está cerrado; el siguiente es el **punto 2**: mirar un ejemplo clásico (Schelling o similar) solo para *ver* emergencia con los ojos.

---

## 4. ¿Qué significa la fila “Local → emergente”?

Es el corazón del ABM: **programas comportamientos pequeños** (por agente) y **observas resultados grandes** (de toda la sociedad) que nadie escribió como una instrucción global.

### 4.1 Los dos lados de la flecha

| Lado | Nombre | Pregunta que responde | ¿Dónde vive en el código? |
|------|--------|------------------------|---------------------------|
| **Local** | Regla / decisión del agente | “¿Qué hago *yo* ahora, con lo que veo?” | Dentro del `for` de cada agente |
| **Emergente** | Patrón / métrica del sistema | “¿Qué está pasando *en conjunto*?” | Fuera: medias, Gini, plots, %C |

La flecha **→** no es magia: significa “después de muchas interacciones locales repetidas en el tiempo, al **agregar** aparece un patrón”.

### 4.2 Ejemplo numérico mínimo (tu v0)

**Regla local** (la programas):

> Si mi altruismo \(\alpha > 0.5\), elijo Cooperar; si no, No cooperar.

Eso solo habla de **un** agente. No dice nada de “la sociedad será justa” ni “habrá desigualdad”.

**Lo emergente** (lo mides, no lo ordenas):

- Tras 200 ticks con 80 % egoístas, el **% de cooperación global** baja al 15 %.
- El **Gini** de riqueza sube.
- La **felicidad media** cae.

Tú **no** escribiste:

```text
if porcentaje_egoistas > 0.7:
    sociedad.cooperacion = 0.15
```

Eso salió de sumar muchas decisiones locales. Por eso se llama **emergente**: aparece al nivel del sistema.

### 4.3 Analogía cotidiana

- **Local:** cada conductor decide “¿cambio de carril?” según lo que ve delante.
- **Emergente:** un atasco en toda la autopista.

Nadie programó “crear atasco”; el atasco **emerge** de reglas locales + densidad + interacción.

Otro clásico: **Schelling** — regla local “si pocos vecinos son de mi tipo, me mudo” → emerge segregación de barrios, aunque nadie quiera un barrio 100 % separado.

### 4.4 Qué es emergente y qué no

| ¿Es emergente? | Ejemplo | Por qué |
|----------------|---------|---------|
| Sí | “Con hubs, la desigualdad crece más que en un grafo aleatorio” | Comparas runs; el patrón no es una regla de un nodo |
| Sí | “La cooperación colapsa al añadir free-riders” | Resultado agregado |
| No | “El agente 7 elige C porque \(\alpha=0.9\)” | Eso es la regla local aplicándose |
| No | “Ponemos impuesto del 20 % a todos” | Eso es **regla global del entorno**, no emergencia (aunque luego sus *efectos* sí puedan medirse como emergentes) |

Ojo: una **política** (impuesto, Estado) es regla de entorno. Los **efectos** de esa política sobre Gini o \(\bar{u}\) sí se estudian como fenómenos emergentes del modelo.

### 4.5 Por qué importa en tu TFG

Las preguntas de la ficha (“¿el mercado libre promueve el bien común?”, “¿una minoría impone su opinión?”) **no se responden programando el sí/no**.

Se responden así:

1. Fijas reglas locales + entorno (p. ej. poco Estado).  
2. Simulas.  
3. Miras métricas emergentes.  
4. Concluyes: *bajo estas hipótesis*, pasa X.

Eso es exactamente lo de la reunión: **condiciones de validez**, no verdades absolutas.

### 4.6 Frase para memorizar

> **Local** = lo que decide cada agente.  
> **Emergente** = lo que descubres al mirar a todos a la vez.  
> La flecha = el paso del tiempo + las interacciones (message passing en el grafo).

### 4.7 Mini-check

Si en una defensa te preguntan “¿dónde está lo emergente en tu trabajo?”, apuntas al **gráfico** (% cooperación, Gini, \(\bar{u}\)), no al `if alpha > 0.5` del agente.

---

## 5. ¿Qué son %C y Gini?

Son dos **métricas globales** (emergentes). Se calculan mirando a *todos* los agentes; no son un campo mágico dentro de un agente.

### 5.1 %C — porcentaje de cooperación

- **C** = *Cooperate* (cooperar).
- **D** = *Defect* (no cooperar / aprovecharse), jerga del dilema del prisionero / bien público.

\[
\%C(t) = \frac{\text{agentes que eligieron C en el tick } t}{N} \times 100
\]

**Ejemplo:** 200 agentes; en un tick cooperan 40 → \(\%C = 20\%\).

Mide **qué fracción eligió C en esa ronda** (puede cambiar cada tick). No es “% de gente buena de carácter”, sino el comportamiento **en ese momento**.

A veces se escribe como fracción \(c \in [0,1]\) (0,20) en lugar de 20 %; es lo mismo.

### 5.2 Gini — coeficiente de desigualdad

Número entre **0 y 1** que resume si una cantidad (casi siempre la **riqueza** \(w\); a veces también \(u\)) está repartida igual o concentrada.

| Gini | Significado |
|------|-------------|
| **0** | Igualdad perfecta (todos igual) |
| **cerca de 1** | Uno (o unos pocos) tienen casi todo |
| Valores medios | Desigualdad intermedia |

**Intuición:** ordenas de más pobre a más rico y miras cómo se acumula la riqueza; si se aleja de “todos van a la par”, el Gini sube.

**Fórmula típica en código** (\(w_i \geq 0\), ordenados de menor a mayor \(w_{(1)} \leq \cdots \leq w_{(N)}\)):

\[
G = \frac{2\sum_{i=1}^{N} i\, w_{(i)}}{N \sum_{i=1}^{N} w_{(i)}} - \frac{N+1}{N}
\]

### 5.3 Por qué las miramos juntas

| Métrica | Pregunta |
|---------|----------|
| \(\bar{u}\) (felicidad/utilidad media) | ¿El “bienestar” promedio es alto? |
| **%C** | ¿Hay cooperación? |
| **Gini(\(w\))** | ¿La riqueza está concentrada? |

Puede pasar: utilidad media alta **y** Gini alto → bien el promedio, mal el reparto. Eso es oro para discutir mercado libre vs bien común.

### 5.4 En una frase

- **%C:** % de agentes que **cooperaron en ese tick**.  
- **Gini:** 0 = todos iguales en riqueza; 1 = máxima desigualdad.

---

## 6. Punto 2 del aprendizaje ABM: un ejemplo clásico (Schelling)

**Objetivo del punto 2:** ver con los ojos que una **regla local inocente** produce un **patrón global** que nadie ordenó. No hace falta implementar Schelling en el TFG; solo interiorizar la idea.

### 6.1 El modelo de Schelling (segregación) en 1 minuto

- Hay una **rejilla** (como un tablero): cada casilla está vacía o la ocupa un agente de tipo **A** o **B** (dos “colores”).
- **Regla local** de cada agente:  
  > “Miro a mis vecinos. Si la fracción de vecinos de *mi* tipo es menor que un umbral \(T\) (p. ej. 30–50 %), **me mudo** a una casilla vacía al azar.”
- Se repiten **ticks**: quien está “infeliz” se mueve.
- **Emergente:** el mapa acaba en **barrios muy separados** (manchas de un solo color), aunque \(T\) sea moderado y nadie haya pedido “crear guetos”.

Eso es **local → emergente** en estado puro.

### 6.2 Mapa a las 5 piezas

| Pieza | En Schelling |
|-------|----------------|
| Agente | Persona A o B en una casilla |
| Estado | Tipo (A/B) + posición |
| Entorno | La rejilla + quiénes son vecinos + umbral \(T\) |
| Tick | Ronda de mudanzas |
| Regla local | “Si % vecinos como yo \(< T\), me muevo” |
| Emergente | Segregación espacial del tablero |

### 6.3 Qué debes “llevarte” (no memorizar el paper)

1. El resultado global **no está en la regla**. La regla solo habla de *mi* umbral de confort.  
2. Un poco de preferencia local (“quiero algunos vecinos como yo”) puede amplificarse en el sistema.  
3. Por eso en tu TFG mides **%C, Gini, \(\bar{u}\)**: son el equivalente a “mirar el tablero al final”.

### 6.4 Cómo hacer el punto 2 en la práctica (30–45 min)

1. Busca en el navegador: **“Schelling segregation model interactive”** (hay demos web).  
2. Deja \(T\) bajo (~20–30 %) y pulsa run: ¿ya se separan colores?  
3. Sube \(T\) (~50–70 %): la segregación suele **acentuarse**.  
4. Anota en una frase: *“Regla local = umbral; emergente = manchas / segregación.”*

Si no quieres demo web: mira un vídeo corto “Schelling model explained” (5–10 min) y pausa en el *antes/después* del tablero.

### 6.5 Puente a *tu* prototipo (cooperación en grafo)

Schelling no es tu modelo, pero la lógica es la misma:

| Schelling | Tu v0 |
|-----------|--------|
| Rejilla + vecinos espaciales | **Grafo** + vecinos por aristas |
| Moverse si incómodo | Elegir **C o D** según \(\alpha\) / utilidad |
| Segregación visible en el mapa | **%C**, **Gini**, \(\bar{u}\) en plots |
| Umbral \(T\) | Parámetros: % egoístas, coste de cooperar, topología |

Misma ciencia: reglas locales + interacción + tiempo → métricas emergentes.

### 6.6 Alternativa (si Schelling no te llama)

**Bien público / dilema del prisionero en red:**

- Local: cooperar cuesta; no cooperar aprovecha lo que aportan otros.  
- Emergente: con muchos D, el bien público se hunde (%C y \(\bar{u}\) caen).

Es aún más cerca de tu v0; Schelling es mejor para *ver* emergencia en una imagen.

### 6.7 Criterio de “punto 2 hecho”

Sabes el punto 2 cuando puedes decir, sin leer:

> “En Schelling cada agente solo mira su umbral local; al cabo de muchas mudanzas el sistema se segrega. En mi TFG cada agente solo elige C/D; al cabo de muchos ticks miro %C y Gini.”

### 6.8 Siguiente

**Punto 3:** escribir de memoria el pseudocódigo del bucle (`inicializar → for tick → decidir → aplicar → métricas`).

---

## 7. Prisoner’s dilemma, más clásicos, ¿entran en mi modelo? ¿Schelling? ¿Vecinos 4 u 8?

### 7.1 Prisoner’s dilemma (dilema del prisionero) — en corto

Dos jugadores, cada uno elige **C** (cooperar) o **D** (traicionar / *defect*).

Payoffs típicos (números de ejemplo):

| Tú \ El otro | Él C | Él D |
|--------------|------|------|
| **Tú C** | ambos bien (p. ej. 3, 3) | tú muy mal, él muy bien (0, 5) |
| **Tú D** | tú muy bien, él muy mal (5, 0) | ambos regular-mal (1, 1) |

**Tensión:** lo mejor *para ti en una partida* suele ser D; lo mejor *para los dos juntos* es C/C. Si ambos razonan así → acaban en D/D (peor para el bien común).

**En red (tu TFG):** no son solo 2 jugadores: cada agente juega (o aporta) respecto a **sus vecinos**. Cooperar cuesta; no cooperar se aprovecha del esfuerzo ajeno.  
Eso enlaza directo con la pregunta de la ficha: *“¿pueden subsistir comunidades con individuos que no promueven el bien común?”*

**Bien público (*public goods game*):** primo del PD. Aportas al “bote” común (cuesta); el bote se reparte (o beneficia a vecinos). Free-riders = D. Muy natural para “bien común”.

### 7.2 ¿Hay más clásicos importantes?

Sí, como **vocabulario / referencias**, no como 10 modelos a implementar:

| Clásico | Idea local | Emergente típico | ¿Cerca de tu ficha? |
|---------|------------|------------------|---------------------|
| **PD / bien público en red** | C vs D | Cooperación o colapso | ★★★ (bien común, free-riders) |
| **Schelling** | Mudarse si “pocos como yo” | Segregación | ★ (arquitectura / homofilia; no es el núcleo) |
| **DeGroot / voter / Ising de opinión** | Actualizar opinión con vecinos | Consenso o polarización | ★★★ (influencia, minoría impone opinión) |
| **SIR / contagio** | Infectar vecinos | Epidemia de idea/rumor | ★★ (desinformación en la ficha) |
| **Axelrod (cultura / cooperación)** | Imitar / estrategias C-D | Difusión de normas o TIT-FOR-TAT | ★★ |
| **Schelling no; mercado/riqueza ABM** | Intercambiar / acumular | Desigualdad (Gini) | ★★★ (mercado libre) |
| **Juego de la vida** | Reglas de celdas | Patrones | Solo pedagogía, no tu TFG |

Para el **v0**, el clásico “hermano mayor” es **PD/bien público en grafo**. Opinión/contagio = capa siguiente. Schelling = ejemplo didáctico (y opcional más tarde).

### 7.3 ¿Los clásicos son solo paralelos o debo tenerlos en cuenta en mi modelo?

**Las dos cosas, con matices:**

1. **Paralelos / estado del arte:** en la memoria explicas: “mi trabajo se enmarca en ABM en redes; me inspiro en PD, difusión de opinión, etc.” No copias Schelling entero.
2. **Dentro del modelo:** no “metas Schelling + PD + SIR + DeGroot” a la vez. Eliges **mecanismos**:
   - v0: **cooperación tipo PD/bien público** + riqueza + \(u\) en un **grafo**.
   - v1: + parámetro Estado/mercado.
   - luego: + **opinión** (tipo DeGroot/voter) si atacas “minoría impone opinión”.
   - contagio de ideas: variante de difusión.
   - segregación tipo Schelling: solo si quieres que los agentes **creen/rompan enlaces** o se “muden” en el grafo (homofilia). Eso es un módulo extra, no el mínimo.

**Regla:** los clásicos son **biblioteca de ideas**; tu modelo es **una composición pequeña** alineada con las preguntas de la ficha.

### 7.4 ¿Schelling podría estar dentro de mi modelo? ¿Es necesario?

| Pregunta | Respuesta |
|----------|-----------|
| ¿Podría? | **Sí**, como extensión: p. ej. agentes rompen aristas con vecinos “muy distintos” y forman enlaces con similares → segregación en el grafo (homofilia). |
| ¿Es necesario para el TFG / v0? | **No.** Tu ficha habla de mercado, bien común, influencia, arquitectura relacional. Eso se cubre con grafo fijo + PD/economía (+ opinión después). |
| ¿Para qué sirve Schelling entonces? | Aprender emergencia; citarlo; opcional en fase avanzada si estudias *cómo cambia la red*. |

Tu captura (demo con puntos rojos/verdes/azules) es justo segregación espacial: útil para **ver** el fenómeno; no implica que tu simulador deba ser una rejilla de colores.

### 7.5 ¿Schelling es muy determinista? ¿Llegan siempre a una solución estática?

**No es “un solo destino matemático único”**, pero sí suele **relajarse hacia configuraciones estables**:

- Con la misma regla, **distintas semillas** (colocación inicial aleatoria) → manchas distintas, pero el *tipo* de resultado (segregado) se repite.
- Hay **aleatoriedad** al elegir a dónde mudarse (casilla vacía al azar).
- Cuando casi nadie quiere mudarse, el sistema queda en un **equilibrio / estado cuasi-estacionario** (estático o casi): es normal en Schelling clásico.
- No siempre “perfecto”: a veces quedan fronteras mixtas o agentes atrapados según \(T\), densidad y vacíos.

**En tu modelo puedes (y conviene) ser menos “todo acaba congelado”:**

- Ruido en la decisión (\(\varepsilon\)-greedy, softmax).
- Payoffs que siguen cambiando la riqueza cada tick.
- Barridos de parámetros donde a veces hay equilibrio y a veces oscilación.

“Determinista” ≠ malo: para un TFG, **reproducibilidad** (semilla fija) es buena. Lo importante es no afirmar que el mundo real converge igual.

### 7.6 Vecinos: ¿máximo 4 o 8?

Depende de la **geometría del entorno**:

| Entorno | Vecinos típicos |
|---------|-----------------|
| **Rejilla (Schelling, Game of Life)** | **4** = von Neumann (N,S,E,O) · **8** = Moore ( + diagonales). **Las dos son válidas**; hay que **fijar una** y documentarla. Schelling se ve mucho con **8**. |
| **Tu TFG (red compleja)** | El “máximo” **no es 4 ni 8**. Vecinos = nodos unidos por **aristas**. Un hub puede tener grado 30; otro, grado 2. |

Por eso en la reunión hablan de grafos/redes, no de tablero: la **arquitectura relacional** es la topología (ER, BA, small-world…), no el vecindario de rejilla.

**Sobre tu imagen:** es una **rejilla** con agentes de varios colores y huecos negros (casillas vacías para mudarse). Ahí la pregunta 4 vs 8 aplica. En tu prototipo con NetworkX, la pregunta pasa a ser: *¿quiénes son `neighbors(i)` en el grafo?*

### 7.7 Resumen operativo para ti

1. Aprende Schelling como **demo de emergencia** (punto 2).  
2. Implementa v0 inspirado en **PD / bien público en red** (más alineado con “bien común”).  
3. Cita otros clásicos en la memoria; incorpóralos **por capas** solo si atacan una pregunta de la ficha.  
4. Schelling **no es necesario** en el núcleo.  
5. Vecinos en tu modelo = **grafo**, no 4/8; 4/8 solo si algún día haces un módulo espacial tipo Schelling.

---

## 8. Punto 3 del aprendizaje ABM: el pseudocódigo del bucle

**Objetivo:** escribir de memoria (y entender) el esqueleto de *cualquier* simulación multiagente, incluido tu v0.

### 8.1 El bucle en una frase

> Inicializas agentes y entorno → en cada tick todos observan y deciden → aplicas efectos → actualizas estados → registras métricas.

### 8.2 Pseudocódigo (versión canónica — memorízala)

```text
# --- INICIALIZACIÓN (una vez) ---
crear grafo G con N nodos          # entorno: quién es vecino de quién
para cada nodo i:
    estado[i] = { w, alpha, u, ... }   # estado inicial (aleatorio o por arquetipo)
fijar parámetros globales          # coste c, beneficio b, T ticks, semilla RNG
inicializar logs / métricas vacíos

# --- BUCLE TEMPORAL ---
para tick t = 1 .. T:

    # 1) DECISIÓN (reglas locales; aún no cambias el mundo)
    para cada agente i:
        vecinos = neighbors(G, i)
        accion[i] = decidir(estado[i], estado[vecinos], parámetros)
        # p.ej. C o D según utilidad esperada o si alpha > 0.5

    # 2) RESOLUCIÓN / MESSAGE PASSING (aplicas todas las acciones)
    efectos = calcular_efectos(accion, G, estado)   # payoffs, transferencias...
    para cada agente i:
        estado[i] = actualizar(estado[i], efectos[i])

    # 3) DERIVADOS LOCALES (opcional pero típico)
    para cada agente i:
        estado[i].u = felicidad(estado[i], estado[vecinos])

    # 4) MÉTRICAS GLOBALES (emergente)
    registrar(t, media(u), gini(w), porcentaje_C(accion), ...)

# --- CIERRE ---
guardar CSV / pintar plots
```

### 8.3 Por qué ese orden (y no otro)

| Paso | Qué hace | Si lo haces mal… |
|------|----------|------------------|
| **1. Decidir todos primero** | Simulación **síncrona**: todos ven el mismo “mundo” del tick \(t\) | Si actualizas a mitad de ronda, el agente 50 ve un mundo distinto al 1 → más difícil de razonar |
| **2. Aplicar después** | Las acciones se convierten en cambios de \(w\), etc. | Mezclar decisión y update en un solo paso confunde depuración |
| **3. Recalcular \(u\)** | La felicidad suele depender del estado *ya* actualizado | Si calculas \(u\) antes de aplicar payoffs, mientes |
| **4. Métricas al final del tick** | Fotografía del sistema en \(t\) | Si mides a mitad, el plot no representa un instante coherente |

### 8.4 Las 5 piezas dentro del pseudocódigo

| Pieza | Dónde está en el código de arriba |
|-------|-----------------------------------|
| Agente | El `para cada agente i` |
| Estado | `estado[i]` |
| Entorno | `G`, parámetros globales, vecinos |
| Tick | `para tick t = 1 .. T` |
| Local → emergente | `decidir(...)` es local; `media(u)`, `gini`, `%C` son emergentes |

### 8.5 Versión aún más corta (para decir en voz alta)

```text
init
for each tick:
    everyone decides
    apply all actions
    update utilities
    log metrics
plot
```

Si te sale esto sin mirar, el punto 3 está hecho.

### 8.6 Variantes que verás (no las necesitas ya)

- **Asíncrono:** un agente actúa y el estado cambia antes del siguiente. Más realista a veces; más lío. Para v0 → **síncrono**.
- **Event-driven:** el reloj avanza al próximo evento, no tick fijo. Típico en colas; no tu v0.
- **Continuous time:** ecuaciones diferenciales. Otro mundo; tu TFG es discreto por ticks.

### 8.7 Mini-ejercicio (punto 3 cerrado)

Sin mirar este doc, escribe en un papel o en un `.txt`:

1. El pseudocódigo corto (§8.5).  
2. Una línea de ejemplo de `decidir` (regla local).  
3. Una línea de ejemplo de métrica emergente.

Luego compáralo con §8.2. Si coincide la estructura, pasa al **punto 4**: un mini programa real (aunque sea 20 agentes sin NetworkX).

### 8.8 Puente a archivos de tu repo (cuando los crees)

| Función / módulo | Paso del bucle |
|------------------|----------------|
| `graph_gen.py` | init (entorno) |
| `agent.py` → `decidir` | paso 1 |
| `dynamics.py` → `aplicar` / tick | pasos 2–3 |
| `metrics.py` | paso 4 |
| `simulate.py` | el `for t in range(T)` |

---

## 9. Punto 4 del aprendizaje ABM: mini programa real

**Objetivo:** tocar agente / estado / entorno / tick / local→emergente en código que *corre*, todavía **sin NetworkX**.

### 9.1 Qué hace el mini ejemplo

Archivo: `mini_abm_punto4.py`

- **20 agentes** en un **anillo**: vecinos = anterior y siguiente (entorno mínimo).
- **Estado:** `wealth`, `altruism`.
- **Regla local:** si `altruism > 0.5` → **C**; si no → **D**.
- **Message passing:** quien coopera paga un coste y da beneficio a sus 2 vecinos.
- **Emergente:** cada tick (o cada 10) imprime `%C`, media de riqueza y **Gini**.

### 9.2 Cómo ejecutarlo

```bash
python mini_abm_punto4.py
```

(Usa el Python que ya tienes; no necesita `pip install` extra.)

### 9.3 Qué observar al ejecutarlo

1. `%C` es **constante** en este mini (la regla no cambia `altruism`) → normal.
2. La **riqueza media** y el **Gini** sí evolucionan: los cooperadores “regalan” a vecinos; si un egoísta está entre cooperadores, se aprovecha (free-rider local).
3. Relaciona cada línea del código con el pseudocódigo del **punto 3**.

### 9.4 Experimentos de 2 minutos (para clavarlo)

1. Cambia la semilla `SEED` o el `0.3` (fracción inicial de altruistas) y mira Gini / `w_mean`.  
2. Sube `COST` o baja `BENEFIT_EACH`: ¿los cooperadores se empobrecen más?  
3. (Opcional) Añade ruido: con probabilidad 0.1, el agente hace lo contrario de su regla → `%C` ya no es fijo.

### 9.5 Criterio de “punto 4 hecho”

- [ ] Lo ejecutas y entiendes la tabla que imprime.  
- [ ] Señalas en el archivo: init, decidir, aplicar, métricas.  
- [ ] Explicas en una frase por qué `%C` no cambia y el Gini sí (con la regla actual).

### 9.6 Siguiente (punto 5 / hacia el v0 del TFG)

Sustituir el anillo por un **grafo NetworkX** (ER o BA), poner la decisión greedy por utilidad, y guardar CSV + plots — eso ya es el camino de `02_hoja_ruta_prototipo.md`.

---

## 10. ¿Qué es el punto 5? ¿Hace falta una interfaz visual en el v0?

### 10.1 Punto 5 = puente al prototipo v0 del TFG

Ya no es “aprender el vocabulario ABM”, sino **montar el motor real** (aunque sea feo):

1. Sustituir el anillo por un **grafo NetworkX** (p. ej. Erdős–Rényi y Barabási–Albert).  
2. Estado más claro (`w`, \(\alpha\), `u`) y decisión tipo **utilidad** (o seguir con umbral al principio).  
3. Bucle síncrono del punto 3, con payoffs C/D a **vecinos del grafo**.  
4. Guardar resultados en **CSV** + **3 plots** (`%C`, \(\bar{w}\) o \(\bar{u}\), Gini).  
5. README mínimo: cómo lanzar con una semilla.

Eso es exactamente lo de `02_hoja_ruta_prototipo.md`. El punto 5 **es** empezar ese v0.

### 10.2 ¿Interfaz visual para ver qué pasa?

**Corto:** útil sí; **obligatoria al inicio no**. Para la próxima reunión bastan **gráficos estáticos**. Una UI interactiva suma tiempo y no aporta ciencia si el motor aún no está sólido.

| Nivel | Qué es | Dificultad | Tiempo orientativo | ¿Para v0? |
|-------|--------|------------|--------------------|-----------|
| **A. Plots Matplotlib** | Curvas `%C(t)`, Gini(t), media(u); opcional dibujo del grafo al final | Baja | **2–6 h** encima del motor | **Recomendado** |
| **B. Animación simple** | Guardar frames del grafo (color = C/D o riqueza) → GIF/MP4 | Media | +1–2 días | Nice si sobra tiempo |
| **C. Dashboard (Streamlit/Dash)** | Sliders (N, % egoístas) + plots en el navegador | Media | **+3–7 días** | Después del v0 estable |
| **D. UI “juego” (Pygame, web d3…)** | Agentes moviéndose en vivo, clic, etc. | Alta | **semanas** | No para v0; distracción |

### 10.3 Recomendación práctica

1. **v0 / punto 5:** motor + CSV + **Matplotlib** (nivel A).  
   - Una figura con 3 subplots temporales.  
   - Opcional: `networkx.draw` una vez (nodos coloreados por última acción o por \(w\)).  
2. **Si quieres “verse fácil” en la reunión:** nivel A ya se entiende muy bien en 1 minuto.  
3. **Streamlit (nivel C)** solo cuando el modelo no cambie cada día: es la mejor relación esfuerzo/impacto *después*.  
4. Evita nivel D hasta tener experimentos y métricas claras.

### 10.4 ¿Es complicado? ¿Lleva mucho?

- **Plots (A):** no es complicado; es lo normal en un TFG de simulación. Poco tiempo si ya tienes listas `t`, `pct_c`, `gini`.  
- **Dashboard (C):** no es magia negra, pero **sí come días** (layout, estado de la app, re-ejecutar sims). Compite con mejorar el modelo.  
- **UI rica (D):** sí es mucho tiempo respecto al valor científico del v0.

Frase útil para tutores: *“La interfaz es capa de presentación; el entregable científico es el motor + experimentos reproducibles.”*

### 10.5 Mínimo visual del v0 (checklist)

- [ ] Plot `%C` vs tick  
- [ ] Plot Gini (riqueza) vs tick  
- [ ] Plot utilidad/riqueza media vs tick  
- [ ] (Opcional) snapshot del grafo coloreado  
- [ ] Mismo run reproducible con `--seed 0`

Con eso “se ve” lo emergente sin montar una app.

---

## 11. ¿Qué es el “motor”? ¿GIF? ¿Streamlit/dashboard?

### 11.1 Motor (de la simulación)

**Motor** = la parte del código que **hace la ciencia**, no la que se ve bonita.

Incluye:

- crear el grafo y los agentes  
- el bucle de ticks (decidir → aplicar → actualizar)  
- reglas C/D, payoffs, message passing  
- cálculo de métricas (%C, Gini, medias)  
- guardar números (CSV) de forma reproducible  

**No** es el motor: ventanas, botones, sliders, páginas web, animaciones.

Analogía: en un coche, el **motor** mueve el coche; el salpicadero solo **muestra** velocidad.  
Tu `mini_abm_punto4.py` ya es un motor *mini*. El v0 es el mismo idea con grafo NetworkX y mejor estructura.

Cuando dije “encima del motor” = primero que simule bien; luego añades gráficos.

### 11.2 GIF (en este contexto)

**GIF** = archivo de imagen **animada** (varios fotogramas en bucle), tipo meme que se mueve.

Aquí significaría: cada X ticks dibujas el grafo (nodos coloreados por C/D o riqueza), guardas muchos PNG y los juntas en un `.gif` (o un vídeo MP4). Al abrirlo **ves la evolución** sin reejecutar el código.

- **No** es una app interactiva: solo reproduces la animación.  
- Sirve para la memoria o para enseñar en 10 segundos “cómo se enriquece el hub”.  
- Más trabajo que un plot estático; menos que Streamlit.

### 11.3 Streamlit / dashboard

**Dashboard** = panel de control: números y gráficos en una pantalla, a menudo con controles.

**Streamlit** = librería de Python que monta eso en el **navegador** con poco código. Ejemplo:

- sliders: N agentes, % egoístas, semilla  
- botón “Simular”  
- debajo: los plots de %C, Gini, etc.

Tú (o el tutor) mueves un slider y se relanza la simulación. Muy útil para **explorar**, pero:

- hay que mantener una app además del motor  
- si el modelo cambia cada día, la UI se rompe o te frena  
- por eso: **después** de tener el v0 estable  

Otras opciones del mismo estilo: Dash, Gradio, panel de Jupyter con widgets. La idea es la misma: **capa visual interactiva** encima del motor.

### 11.4 Las tres capas (para no liarte)

```text
[ Motor ]  →  simula y saca números
    ↓
[ Plots / GIF ]  →  enseña esos números (estático o animado)
    ↓
[ Streamlit ]  →  permite jugar con parámetros en el navegador
```

v0 = motor + plots. GIF y Streamlit son extras.

---

## 12. ¿Qué hace falta para ejecutar un `.py` y cómo arreglarlo en tu PC?

### 12.1 Qué es un `.py` y qué se necesita

Un archivo `.py` es **código fuente** (texto). No es un `.exe`: hace falta un **intérprete Python** que lo lea y lo ejecute.

Mínimo necesario:

1. **Python instalado** (tú ya tienes 3.13 en `C:\Users\nacho\AppData\Local\Programs\Python\Python313`).
2. Una forma de lanzarlo:
   - **Terminal** (recomendado): `py mini_abm_punto4.py`
   - O el botón ▶ de Cursor / VS Code / PyCharm
3. Estar en la **carpeta correcta** (o pasar la ruta completa al archivo).
4. Si el script usa librerías extra (`networkx`, etc.): `pip install ...` en *ese* Python.

Opcional pero útil: entorno virtual (`venv`) para no mezclar paquetes entre proyectos.

### 12.2 Formas habituales de ejecutarlo

| Forma | Comando / acción | Notas |
|-------|------------------|-------|
| Launcher de Windows | `py mini_abm_punto4.py` | **La más fiable en tu PC** |
| Python explícito | `& "C:\Users\nacho\AppData\Local\Programs\Python\Python313\python.exe" mini_abm_punto4.py` | Siempre apunta al bueno |
| Cursor | Terminal integrado → mismo comando | Carpeta de trabajo = `tfg` |
| Doble clic en el `.py` | Abre el programa asociado | En tu PC abre **PyCharm**, no “ejecuta y muestra resultado” en una ventana fija |

### 12.3 Qué hay raro en tu máquina (diagnóstico)

1. **`py` funciona** → Python 3.13.2 OK.  
2. **`python` en PATH** te puede pillar antes **`C:\cygwin64\bin\python`** (Cygwin), que no es el de Windows “normal” y puede colgarse o comportarse raro.  
3. También existen stubs de la Microsoft Store (`WindowsApps\python.exe` de tamaño 0): a veces abren la Store en lugar de ejecutar.  
4. La extensión **`.py` está asociada a PyCharm** (`pycharm64.exe`): al hacer doble clic, **abre el IDE**, no corre el script en consola.

Por eso “me sale esto” suele ser: se abre PyCharm, o `python` no responde / abre la Store, o un error de “no se reconoce el comando”.

### 12.4 Cómo arreglarlo (práctico)

**A. Para hoy (sin tocar el sistema):** en PowerShell o en la terminal de Cursor:

```powershell
cd C:\Users\nacho\Downloads\tfg
py mini_abm_punto4.py
```

**B. Si quieres que `python` funcione bien:**

1. Settings → **Administrar alias de ejecución de aplicaciones** → desactiva *python.exe* y *python3.exe* (stubs de la Store).  
2. Asegúrate de que en el PATH,  
   `C:\Users\nacho\AppData\Local\Programs\Python\Python313`  
   esté **antes** que `Cygwin` y que `WindowsApps`.  
3. Cierra y abre la terminal; prueba: `python --version` → debe decir 3.13.x.

**C. Si el doble clic te abre PyCharm y no quieres eso:**

- Clic derecho en un `.py` → Abrir con → elige `py.exe` o el `python.exe` de Python313 → marca “siempre”.  
- O sigue usando terminal (mejor para ver el print).

**D. Desde Cursor:** abre la carpeta `tfg`, terminal, `py mini_abm_punto4.py`.

### 12.5 Errores típicos y significado

| Síntoma | Causa habitual | Qué hacer |
|---------|----------------|-----------|
| Se abre PyCharm / otro IDE | Asociación de `.py` | Usar terminal, o cambiar “abrir con” |
| Ventana negra que se cierra al instante | Doble clic sin pausa al final | Ejecutar desde terminal |
| `no se reconoce 'python'` | PATH / Store stub | Usar `py` o arreglar PATH |
| `python` se queda colgado | Cygwin o stub Store | Usar `py` o python.exe completo |
| `ModuleNotFoundError: networkx` | Falta paquete | `py -m pip install networkx` |
| `No such file` | Mal directorio | `cd` a `tfg` primero |

### 12.6 Resumen

Para este TFG: instala/usa **Python 3**, ejecuta siempre con **`py archivo.py`** desde la carpeta del proyecto. El doble clic no es la forma fiable de “ver el resultado” del mini ABM.

---

## 13. ¿Qué hace `mini_abm_punto4.py`? (objetivos, resultados, dirección + cada función)

### 13.1 Objetivo

Ejercicio de aprendizaje (punto 4): ver en código real las piezas ABM **sin NetworkX**.

Simula una “sociedad” mínima de 20 agentes donde:

- algunos **cooperan** (pagan un coste y benefician a vecinos),
- otros **no** (free-riders),
- y miramos si emerge **desigualdad** (Gini) aunque el % de cooperadores no cambie.

No pretende ser el TFG completo; es el banco de pruebas antes del v0.

### 13.2 Dirección (hacia dónde apunta)

```text
anillo fijo + regla alpha>0.5
        ↓
mismo bucle, pero grafo NetworkX + mejor decisión + plots
        ↓
v0 del TFG (bien común / mercado en redes)
```

Conceptos que ya practica: tick síncrono, regla local, message passing, métricas emergentes (%C, media, Gini).

### 13.3 Resultados que produce

Al ejecutar, imprime una tabla. Con `SEED=0` típico:

| Qué miras | Qué pasa | Por qué |
|-----------|----------|---------|
| **%C** | Se queda en 15% | La regla no cambia `altruism`; siempre los mismos cooperan |
| **w_mean** | Sube | Cada C mete `2 × BENEFIT_EACH - COST` de riqueza neta al sistema (0.09 por cooperador/tick) |
| **gini** | Sube (~0.04 → ~0.5) | Quien está al lado de un C cobra beneficio sin pagar si es D → desigualdad |

Eso es el “resultado científico” del mini: **cooperación fija + free-riding local → Gini creciente**.

### 13.4 Constantes (arriba del archivo)

| Nombre | Valor | Rol |
|--------|-------|-----|
| `N` | 20 | Número de agentes |
| `T` | 50 | Número de ticks |
| `COST` | 0.15 | Lo que pierde quien elige C |
| `BENEFIT_EACH` | 0.12 | Lo que gana **cada** vecino si i coopera |
| `SEED` | 0 | Semilla RNG → mismo experimento reproducible |

### 13.5 Función `neighbors(i)`

**Qué hace:** devuelve los índices de los dos vecinos del agente `i` en un **anillo**.

- Agente `0` → vecinos `19` y `1`  
- Agente `5` → vecinos `4` y `6`  
- El `% N` hace que el primero y el último estén conectados.

**Rol ABM:** define el **entorno** local (quién interactúa con quién). En el v0 esto lo sustituye NetworkX (`G.neighbors(i)`).

### 13.6 Función `gini(wealth)`

**Qué hace:** calcula el **coeficiente de Gini** de la lista de riquezas (0 = igualdad, cerca de 1 = muy desigual).

Pasos internos:

1. Ordena las riquezas (y evita negativos con `max(0, w)`).  
2. Si la suma es ~0, devuelve 0.  
3. Aplica la fórmula discreta estándar con pesos `1..n`.

**Rol ABM:** métrica **emergente global** (no es estado de un agente).

### 13.7 Función `main()`

**Qué hace:** orquesta toda la simulación (init + bucle + prints). Es el “conductor”.

Bloques:

1. **`rng = random.Random(SEED)`** — azar controlado.  
2. **Init estado:**  
   - `wealth[i] = 1.0` para todos  
   - `altruism[i] = 0.9` con prob. 30%, si no `0.2`  
3. **Cabecera** de la tabla.  
4. **`for t in 1..T`** — cada tick:  
   - **Decidir:** `C` si `altruism > 0.5`, si no `D` (regla local; aún no toca `wealth`).  
   - **Aplicar:** si `C`, resta `COST` a i y suma `BENEFIT_EACH` a cada vecino (`delta`, luego se suma a `wealth`, sin bajar de 0).  
   - **Métricas:** `%C`, media de wealth, Gini; imprime en t=1, cada 10 ticks, y al final.  
5. **Pie** recordando las 5 piezas ABM.

### 13.8 El `if __name__ == "__main__":`

Significa: “solo llama a `main()` si ejecutas este archivo directamente” (`py mini_abm_punto4.py`), no si alguien lo importa como módulo desde otro `.py`.

### 13.9 Mapa rápido código ↔ ABM

| Trozo de código | Pieza |
|-----------------|--------|
| índice `i`, listas `wealth`/`altruism` | Agente + estado |
| `neighbors` / anillo | Entorno |
| `for t in range(...)` | Tick |
| `altruism[i] > 0.5 → C` | Regla local |
| `%C`, `w_mean`, `gini` | Emergente |
