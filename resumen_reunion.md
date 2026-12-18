# Resumen de la reunión TFG (~18 min)

**Contexto:** reunión de planteamiento del TFG. En la grabación solo se oye a la otra persona (tutor/es); tus intervenciones aparecen como silencios.

## Idea del proyecto

Simular una **sociedad con agentes** conectados en un **grafo**:

- Cada persona/nodo tiene valores (riqueza, “felicidad”, preferencias…).
- Las acciones de unos afectan a otros (dinámica social).
- Mecanismo tipo **paso de mensajes / dinámica en grafos** (análogo a modelos de epidemiología: cómo se propaga algo en la red).
- Opcionalmente, conectar agentes a un **LLM** con personalidad para decidir qué harían en una situación.

## Enfoque recomendado (por capas)

1. **Empezar simple:** entorno totalmente simulado (sin ajustar aún a España u otro país).
2. Definir bien qué es “felicidad” / utilidad y cómo evoluciona el sistema.
3. Luego, si encaja, **calibrar** con datos reales (p. ej. censales, encuestas de felicidad) para que los agentes se parezcan a colectivos demográficos.
4. Explorar **modelos político-económicos** (desde poco Estado hasta muy autoritario, y mixtos) y bajo qué condiciones “funcionan”.

## Parte técnica (prioridad inicial)

- Bucle de simulación: agentes interactúan → se actualiza el grafo → repetición.
- Construir el sistema **desde cero** (no solo usar librerías hechas): da solidez y sirve para otros problemas (epidemiología, polarización en redes, etc.).

## Organización / plazos

- Presentación orientativa: **febrero** (2.º semestre); arranque fuerte desde **septiembre**.
- Puedes **empezar ya** (antes de vacaciones) si quieres.
- Dudas por **correo**; más reuniones **antes de agosto** si hace falta.
- Formalizar el TFG cuando abran el proceso (correo indicando acuerdo con los tutores).

## Tus intervenciones detectadas (audio no audible)

Pausas largas interpretadas como tus respuestas, entre otras:

| Momento | Duración aprox. | Contexto probable |
|--------:|----------------:|-------------------|
| 02:42–03:10 | ~28 s | Respuesta a “¿qué te ha hecho pensar en este proyecto?” |
| 04:55–04:58 | ~3 s | Breve confirmación |
| 08:52–11:05 | varias | Preguntas / comentarios durante la explicación |
| 12:48–15:46 | varias (hasta ~11 s) | Organización, plazos, cómo empezar |
| 17:01–17:10 | ~9 s | Cierre / formalización del TFG |

## Archivos

- Transcripción completa: `transcripcion.md`
- Vídeo (movido por espacio en C:): `D:\tfg-work\Grabación de pantalla 2026-07-03 172856.mp4`
- Audio extraído: `D:\tfg-work\audio_entrevista.wav`

**Limitación:** la transcripción literal usa Whisper *tiny* (disco C: casi lleno); hay errores de reconocimiento. El resumen de arriba es la lectura más fiable del contenido.
