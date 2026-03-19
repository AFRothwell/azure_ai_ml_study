from __future__ import annotations

import functools
import io
import math
import os
import tempfile
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional


DEFAULT_PROVIDER = "local_whisper"
DEFAULT_LOCAL_WHISPER_MODEL = "tiny"
DEFAULT_MAX_CHUNK_SECONDS = 600


@dataclass
class TranscriptionOutcome:
    text: str
    duration_seconds: float | None
    chunk_count: int


def wav_duration_seconds(audio_bytes: bytes) -> float | None:
    try:
        with wave.open(io.BytesIO(audio_bytes), "rb") as wav:
            frame_rate = wav.getframerate()
            if frame_rate <= 0:
                return None
            return wav.getnframes() / float(frame_rate)
    except (wave.Error, EOFError):
        return None


def split_wav_chunks(audio_bytes: bytes, max_chunk_seconds: int) -> list[bytes]:
    if max_chunk_seconds <= 0:
        return [audio_bytes]

    with wave.open(io.BytesIO(audio_bytes), "rb") as wav:
        params = wav.getparams()
        frame_rate = wav.getframerate()
        if frame_rate <= 0:
            return [audio_bytes]

        frames_per_chunk = int(frame_rate * max_chunk_seconds)
        if frames_per_chunk <= 0:
            return [audio_bytes]

        total_frames = wav.getnframes()
        if total_frames <= frames_per_chunk:
            return [audio_bytes]

        chunks: list[bytes] = []
        full_chunk_count = int(math.ceil(total_frames / frames_per_chunk))
        wav.rewind()

        for _ in range(full_chunk_count):
            frames = wav.readframes(frames_per_chunk)
            if not frames:
                break
            out = io.BytesIO()
            with wave.open(out, "wb") as chunk_wav:
                chunk_wav.setparams(params)
                chunk_wav.writeframes(frames)
            chunks.append(out.getvalue())

        return chunks or [audio_bytes]


def _resolve_provider(provider: str | None = None) -> str:
    value = (provider or os.environ.get("TRANSCRIPTION_PROVIDER", DEFAULT_PROVIDER)).strip().lower()
    if not value:
        return DEFAULT_PROVIDER
    return value


@functools.lru_cache(maxsize=4)
def _load_local_whisper_model(model_name: str):
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise RuntimeError(
            "faster-whisper is not installed. Install dependencies from frontend/requirements.txt."
        ) from exc

    # CPU-friendly defaults for local usage.
    return WhisperModel(model_name, device="cpu", compute_type="int8")


def _transcribe_single_chunk_local_whisper(
    audio_bytes: bytes,
    *,
    model: str,
    file_name: str,
) -> str:
    model_name = model or os.environ.get("LOCAL_WHISPER_MODEL", DEFAULT_LOCAL_WHISPER_MODEL)
    whisper_model = _load_local_whisper_model(model_name)

    suffix = Path(file_name).suffix or ".wav"
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        segments, _ = whisper_model.transcribe(
            tmp_path,
            vad_filter=True,
        )
        text = " ".join(segment.text.strip() for segment in segments if segment.text.strip()).strip()
        return text
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass


def _transcribe_single_chunk_openai(
    audio_bytes: bytes,
    *,
    model: str,
    file_name: str,
) -> str:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("openai package is not installed.") from exc

    client = OpenAI(api_key=api_key)
    file_obj = io.BytesIO(audio_bytes)
    file_obj.name = file_name
    result = client.audio.transcriptions.create(model=model, file=file_obj)
    text = getattr(result, "text", "")
    return text.strip() if isinstance(text, str) else ""


def transcribe_audio_with_chunking(
    audio_bytes: bytes,
    *,
    file_name: str = "feedback_clip.wav",
    model: str = DEFAULT_LOCAL_WHISPER_MODEL,
    max_chunk_seconds: int = DEFAULT_MAX_CHUNK_SECONDS,
    provider: str | None = None,
    progress_callback: Optional[Callable[[int, int], None]] = None,
) -> TranscriptionOutcome:
    active_provider = _resolve_provider(provider)

    duration = wav_duration_seconds(audio_bytes)
    chunks = [audio_bytes]
    if duration and duration > max_chunk_seconds:
        try:
            chunks = split_wav_chunks(audio_bytes, max_chunk_seconds=max_chunk_seconds)
        except (wave.Error, EOFError):
            chunks = [audio_bytes]

    transcripts: list[str] = []
    total_chunks = len(chunks)
    if progress_callback:
        progress_callback(0, total_chunks)

    for idx, chunk in enumerate(chunks, start=1):
        chunk_name = file_name
        if len(chunks) > 1:
            chunk_name = f"feedback_clip_part_{idx}.wav"

        if active_provider == "local_whisper":
            text = _transcribe_single_chunk_local_whisper(
                chunk,
                model=model,
                file_name=chunk_name,
            )
        elif active_provider == "openai_api":
            text = _transcribe_single_chunk_openai(
                chunk,
                model=model,
                file_name=chunk_name,
            )
        elif active_provider == "azure_openai":
            raise RuntimeError("Provider 'azure_openai' is reserved but not wired yet.")
        else:
            raise RuntimeError(
                f"Unknown transcription provider '{active_provider}'. "
                "Use local_whisper, openai_api, or azure_openai."
            )

        if text:
            transcripts.append(text)
        if progress_callback:
            progress_callback(idx, total_chunks)

    merged = "\n".join(transcripts).strip()
    return TranscriptionOutcome(
        text=merged,
        duration_seconds=duration,
        chunk_count=len(chunks),
    )
