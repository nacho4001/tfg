"""Transcribe interview audio; long pauses = user's inaudible replies."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

AUDIO = Path(r"D:\tfg-work\audio_entrevista.wav")
OUT = Path(r"D:\tfg-work\transcripcion.md")
OUT_COPY = Path(r"C:\Users\nacho\Downloads\tfg\transcripcion.md")
# Gaps longer than this (seconds) between spoken segments = user responding
PAUSE_THRESHOLD = 2.5


def fmt(t: float) -> str:
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    if h:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def load_wav_mono16k(path: Path) -> np.ndarray:
    """Load 16-bit PCM WAV as float32 in [-1, 1] (avoids PyAV decode)."""
    with wave.open(str(path), "rb") as wf:
        assert wf.getnchannels() == 1, wf.getnchannels()
        assert wf.getsampwidth() == 2, wf.getsampwidth()
        assert wf.getframerate() == 16000, wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def main() -> None:
    # "tiny" uses less RAM (C: nearly full; cache on D: via HF_HOME)
    print("Loading model (tiny)...", flush=True)
    model = WhisperModel("tiny", device="cpu", compute_type="int8")

    print("Loading WAV...", flush=True)
    audio = load_wav_mono16k(AUDIO)

    print("Transcribing...", flush=True)
    segments, info = model.transcribe(
        audio,
        language="es",
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=500),
        word_timestamps=False,
    )

    lines: list[str] = []
    lines.append("# Transcripción de la entrevista")
    lines.append("")
    lines.append(
        f"- Duración detectada: ~{info.duration:.0f}s "
        f"(idioma: {info.language}, prob. {info.language_probability:.2f})"
    )
    lines.append(
        "- **Nota:** tu micrófono no se escucha en la grabación. "
        "Las pausas largas se marcan como tus respuestas."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    prev_end = 0.0
    n_speech = 0
    n_pauses = 0

    for seg in segments:
        text = (seg.text or "").strip()
        if not text:
            continue

        gap = seg.start - prev_end
        if gap >= PAUSE_THRESHOLD and prev_end > 0:
            n_pauses += 1
            lines.append(
                f"**[{fmt(prev_end)} – {fmt(seg.start)}] TÚ** "
                f"*(respuesta no audible, ~{gap:.0f}s)*"
            )
            lines.append("")

        n_speech += 1
        lines.append(f"**[{fmt(seg.start)} – {fmt(seg.end)}] OTRA PERSONA**")
        lines.append(text)
        lines.append("")
        prev_end = seg.end

    # Trailing pause at end of recording
    if info.duration - prev_end >= PAUSE_THRESHOLD and prev_end > 0:
        n_pauses += 1
        lines.append(
            f"**[{fmt(prev_end)} – {fmt(info.duration)}] TÚ** "
            f"*(posible respuesta no audible al final, "
            f"~{info.duration - prev_end:.0f}s)*"
        )
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        f"*Segmentos de voz: {n_speech} · Pausas marcadas como tuyas: {n_pauses}*"
    )

    text = "\n".join(lines)
    OUT.write_text(text, encoding="utf-8")
    try:
        OUT_COPY.write_text(text, encoding="utf-8")
        print(f"Done. Wrote {OUT} and {OUT_COPY}", flush=True)
    except OSError as exc:
        print(f"Done. Wrote {OUT} (copy to tfg failed: {exc})", flush=True)
    print(f"Speech segments: {n_speech}, user-pause markers: {n_pauses}", flush=True)


if __name__ == "__main__":
    main()
