# Libre mercado, influencia y bien común: simulación de dinámicas socioeconómicas en redes complejas

**Trabajo de Fin de Grado**  
**Tutores:** Manuel Hernández · Oriol Pujol  
**Ámbito:** Redes complejas · Ciencias sociales computacionales  

> Documento en construcción. Apartados marcados con *[por completar]* se rellenarán tras más experimentos y revisión bibliográfica.

---

## Índice

1. Introducción  
2. Objetivos  
3. Estado del arte *[por completar]*  
4. Modelo propuesto  
5. Implementación  
6. Experimentos  
7. Discusión *[por completar]*  
8. Conclusiones y trabajo futuro *[por completar]*  
9. Bibliografía *[por completar]*  
10. Anexos  

---

## 1. Introducción

### 1.1 Motivación

Las sociedades humanas pueden entenderse, en una primera aproximación computacional, como un conjunto de individuos que interactúan de forma local y generan fenómenos colectivos: cooperación o su colapso, desigualdad de recursos, difusión de ideas o imposición de opiniones por minorías. La informática ofrece herramientas —en particular **redes complejas** y **modelos basados en agentes (ABM)**— para explorar bajo qué condiciones emergen esos patrones, sin pretender sustituir el análisis sociológico o económico clásico, sino aportar un laboratorio controlado.

Este TFG se enmarca en esa línea: construir un simulador propio donde agentes situados en un grafo toman decisiones (cooperar o no), afectan a sus vecinos (paso de mensajes / externalidades) y permiten medir bienestar agregado, desigualdad y nivel de cooperación.

### 1.2 Preguntas de investigación (ficha del proyecto)

1. ¿Hasta qué punto un sistema de mercado libre puede promover el bienestar general **bajo hipótesis explícitas**?  
2. ¿Pueden subsistir comunidades con individuos que **no** promueven el bien común?  
3. ¿Qué estructuras de red favorecen que una **minoría** imponga su opinión?  
4. ¿Cómo influye la **arquitectura relacional** en fenómenos socioeconómicos complejos?

La estrategia adoptada es por **capas**: primero un núcleo sintético de cooperación y riqueza en red (experimento 1 / v0); después parámetros de intervención tipo “Estado”; más adelante opinión/influencia y, si el tiempo lo permite, calibración con datos reales.

### 1.3 Enfoque metodológico

- **ABM en grafos:** reglas locales → métricas globales emergentes.  
- **Entorno sintético al inicio:** sin censo ni encuestas; reproducibilidad por semilla.  
- **Motor desde cero:** el bucle de simulación y las reglas son código propio; se usan librerías (NetworkX, NumPy, Matplotlib) para grafos, cálculo y visualización.  
- **Condiciones de validez:** los resultados se interpretan *bajo el modelo y parámetros elegidos*, no como prescripción política.

### 1.4 Estructura del documento

La sección 2 fija objetivos. La 4 formaliza el modelo v0. La 5 describe la implementación. La 6 presenta el primer experimento. Las secciones de estado del arte, discusión amplia y conclusiones se ampliarán a lo largo del curso.

---

## 2. Objetivos

### 2.1 Objetivo general

Diseñar e implementar un marco de simulación de dinámicas socioeconómicas en redes complejas que permita estudiar cooperación, desigualdad y (en fases posteriores) influencia, con experimentos reproducibles.

### 2.2 Objetivos específicos (fase actual)

1. Definir un modelo mínimo de agentes en grafo con acciones Cooperar / No cooperar y utilidad operativa.  
2. Implementar un prototipo **v0** ejecutable (Python).  
3. Comparar al menos dos topologías sintéticas y un barrido de composición de arquetipos.  
4. Documentar métricas (% cooperación, Gini de riqueza, utilidad media) y límites del modelo.

### 2.3 Objetivos a medio plazo *[por completar con tutores]*

- Parámetro de redistribución / intervención del “Estado”.  
- Dinámica de opinión (p. ej. DeGroot / voter).  
- Calibración débil con datos reales (opcional).  
- Extensión LLM (opcional, no núcleo).

---

## 3. Estado del arte

*[Por completar]*

Pistas a desarrollar:

- Modelos basados en agentes y juegos en redes (dilema del prisionero, bien público).  
- Dinámica de opiniones (DeGroot, voter models) y contagio en redes.  
- Segregación (Schelling) como ejemplo de emergencia (referencia pedagógica).  
- Desigualdad y métricas (Gini); redes *scale-free* vs aleatorias.  
- Ciencias sociales computacionales y límites de la abstracción.

---

## 4. Modelo propuesto (v0)

### 4.1 Grafo

\(G = (V, E)\) no dirigido. Cada nodo \(i \in V\) es un agente.  
Topologías sintéticas usadas en el experimento 1:

- **Erdős–Rényi (ER):** enlaces aleatorios.  
- **Barabási–Albert (BA):** preferencia por nodos de alto grado (hubs).

### 4.2 Estado del agente

| Símbolo | Significado |
|---------|-------------|
| \(w_i\) | Riqueza |
| \(\alpha_i\) | Altruismo / arquetipo \(\in [0,1]\) |
| \(u_i\) | Utilidad (proxy de “felicidad”) |
| \(a_i \in \{C,D\}\) | Acción en el tick |

**Utilidad operativa (v0):**

\[
u_i = (1-\alpha_i)\, w_i + \alpha_i\, \bar{w}_{\mathcal{N}(i)}
\]

donde \(\bar{w}_{\mathcal{N}(i)}\) es la riqueza media de los vecinos (0 si el nodo está aislado).

### 4.3 Acciones y payoffs (message passing)

En cada tick, de forma **síncrona**:

1. Cada agente elige \(a_i\): si \(\alpha_i > 0{,}5\) entonces \(C\), si no \(D\) *(regla umbral; variante greedy opcional en código)*.  
2. Si \(a_i = C\): el agente paga coste \(c\); cada vecino recibe beneficio \(b\).  
3. Si \(a_i = D\): el agente obtiene ganancia egoísta \(d\) (por defecto pequeña o 0 en el primer experimento).  
4. Se actualiza \(w_i \leftarrow \max(0, w_i + \Delta_i)\) y se recalcula \(u_i\).

### 4.4 Métricas globales

- \(\%C(t)\): porcentaje de agentes que eligen \(C\).  
- \(\bar{u}(t)\), \(\bar{w}(t)\): medias.  
- \(\mathrm{Gini}(w)\): desigualdad de riqueza.

### 4.5 Limitaciones explícitas del v0

No modela mercado de bienes con precios, Estado, opinión, hipergrafos ni datos reales. La “felicidad” es un *proxy*, no una definición filosófica completa.

---

## 5. Implementación

Código en `v0/` (Python 3).

| Módulo | Rol |
|--------|-----|
| `graph_gen.py` | Genera grafos ER / BA |
| `metrics.py` | Gini y agregados |
| `dynamics.py` | Tick: decidir, aplicar payoffs, actualizar \(u\) |
| `simulate.py` | CLI: un run + CSV + figuras |
| `experiments.py` | Experimento 1 (comparación topologías / arquetipos) |
| `requirements.txt` | Dependencias |

Ejecución típica:

```bash
cd v0
py -m pip install -r requirements.txt
py simulate.py --topology ba --n 80 --ticks 150 --seed 0
py experiments.py
```

Detalle del funcionamiento: ver §10 (Anexo) y `v0/README.md`.

---

## 6. Experimentos

### 6.1 Experimento 1 — Topología y composición de arquetipos

**Pregunta.** ¿Cómo cambian cooperación, desigualdad y utilidad media al variar (a) la topología de la red y (b) la fracción de agentes egoístas?

**Diseño.**

| Factor | Valores |
|--------|---------|
| Topología | ER (\(n=80\), \(p=0{,}05\)); BA (\(n=80\), \(m=3\)) |
| Fracción egoísta \(f\) | \(0{,}2,\ 0{,}5,\ 0{,}8\) (resto cooperadores; \(\alpha\in\{0{,}2,\ 0{,}9\}\)) |
| Ticks | 150 |
| Payoffs | \(c=0{,}15\), \(b=0{,}10\), \(d=0\) |
| Semillas | varias (p. ej. 0–4) para media ± dispersión |

**Hipótesis de trabajo.**

- Con más egoístas, \(\%C\) cae (por construcción de la regla umbral es casi inmediato) y el **Gini** tiende a subir si los free-riders se benefician de vecinos cooperadores.  
- En BA, los hubs pueden concentrar beneficios/costes de forma distinta que en ER.

**Resultados (primera ejecución, noviembre 2026).**  
Datos en `v0/output/exp1_summary.csv`; figura resumen en `v0/figures/exp1_topology_vs_egoists.png`. Media sobre 3 semillas:

| Topología | \(f\) egoísta | %C final (aprox.) | Gini final (aprox.) | \(\bar{u}\) final (aprox.) |
|-----------|---------------|-------------------|---------------------|----------------------------|
| ER | 0.2 | ~82 % | ~0.42 | ~49 |
| ER | 0.5 | ~55 % | ~0.48 | ~35 |
| ER | 0.8 | ~21 % | ~0.57 | ~16 |
| BA | 0.2 | ~82 % | ~0.49 | ~101 |
| BA | 0.5 | ~55 % | ~0.58 | ~63 |
| BA | 0.8 | ~21 % | ~0.64 | ~23 |

**Lectura preliminar.**

1. El motor es **estable** (sin NaN; runs reproducibles).  
2. Con decisión por **umbral**, `%C` refleja casi directamente la composición de arquetipos (\(\approx 100(1-f)\%\)), no una “cultura” emergente de cooperación.  
3. Al subir \(f\), **cae** \(\bar{u}\) y **sube** el Gini: más free-riders → peor bienestar medio y más desigualdad (pregunta de bien común).  
4. **BA vs ER:** con la misma \(f\), BA tiende a **mayor Gini** y **mayor \(\bar{u}\)** (los hubs concentran y amplifican flujos de beneficio). La arquitectura relacional importa aunque la regla local sea la misma.  
5. Limitación: para estudiar *adaptación* de la cooperación hará falta decisión `greedy` / aprendizaje / ruido; el umbral basta como baseline controlado.

**Qué aporta al TFG.**  
Base empírica mínima sobre la pregunta 2 de la ficha (bien común con free-riders) y sobre arquitectura relacional (pregunta 4), aún sin mercado libre ni opinión.

### 6.2 Experimentos futuros *[por completar]*

- Barrido de \(c/b\) (dificultad de cooperar).  
- Parámetro de redistribución \(s\).  
- Capa de opinión.  
- Decisión greedy / con ruido \(\varepsilon\).

---

## 7. Discusión

*[Por completar tras resultados y contraste con literatura]*

---

## 8. Conclusiones y trabajo futuro

*[Por completar]*

---

## 9. Bibliografía

*[Por completar — ejemplos a citar]*

- Jackson, *Social and Economic Networks* (selección).  
- Literatura de games on graphs / public goods on networks.  
- Schelling (segregación) como referencia de emergencia.  
- NetworkX documentation / generadores ER, BA.

---

## 10. Anexos

### A. Explicación del código v0

Ver `v0/README.md` y la sección generada en `v0/EXPLICACION.md`.

### B. Material de trabajo previo

- `01_hoja_ruta_tfg.md`, `02_hoja_ruta_prototipo.md`, `04_briefing_reunion2.md`  
- `mini_abm_punto4.py` (prototipo pedagógico en anillo)  
