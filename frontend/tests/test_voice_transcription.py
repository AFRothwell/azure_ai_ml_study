from __future__ import annotations

import io
import math
import os
import sys
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import voice_transcription as vt
from voice_transcription import _resolve_provider, split_wav_chunks, wav_duration_seconds


def _silent_wav_bytes(seconds: int, sample_rate: int = 16000) -> bytes:
    total_frames = seconds * sample_rate
    data = b"\x00\x00" * total_frames  # 16-bit mono silence
    out = io.BytesIO()
    with wave.open(out, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(data)
    return out.getvalue()


class VoiceTranscriptionTests(unittest.TestCase):
    def test_resolve_provider_defaults_to_local_whisper(self) -> None:
        previous = os.environ.get("TRANSCRIPTION_PROVIDER")
        try:
            if "TRANSCRIPTION_PROVIDER" in os.environ:
                del os.environ["TRANSCRIPTION_PROVIDER"]
            self.assertEqual(_resolve_provider(), "local_whisper")
        finally:
            if previous is not None:
                os.environ["TRANSCRIPTION_PROVIDER"] = previous

    def test_resolve_provider_prefers_argument(self) -> None:
        self.assertEqual(_resolve_provider("azure_openai"), "azure_openai")

    def test_wav_duration_seconds(self) -> None:
        clip = _silent_wav_bytes(seconds=3)
        duration = wav_duration_seconds(clip)
        self.assertIsNotNone(duration)
        assert duration is not None
        self.assertAlmostEqual(duration, 3.0, places=1)

    def test_split_wav_chunks_respects_limit(self) -> None:
        clip = _silent_wav_bytes(seconds=25)
        chunks = split_wav_chunks(clip, max_chunk_seconds=10)
        self.assertEqual(len(chunks), 3)

        durations = [wav_duration_seconds(chunk) for chunk in chunks]
        self.assertTrue(all(duration is not None for duration in durations))
        for duration in durations:
            assert duration is not None
            self.assertLessEqual(duration, 10.1)

    def test_split_wav_chunks_returns_single_when_short(self) -> None:
        clip = _silent_wav_bytes(seconds=4)
        chunks = split_wav_chunks(clip, max_chunk_seconds=10)
        self.assertEqual(len(chunks), 1)
        duration = wav_duration_seconds(chunks[0])
        self.assertIsNotNone(duration)
        assert duration is not None
        self.assertTrue(math.isclose(duration, 4.0, abs_tol=0.1))

    def test_progress_callback_reports_chunk_progress(self) -> None:
        clip = _silent_wav_bytes(seconds=25)
        progress_events: list[tuple[int, int]] = []

        with patch.object(vt, "_transcribe_single_chunk_local_whisper", return_value="ok"):
            outcome = vt.transcribe_audio_with_chunking(
                clip,
                max_chunk_seconds=10,
                provider="local_whisper",
                progress_callback=lambda done, total: progress_events.append((done, total)),
            )

        self.assertEqual(outcome.chunk_count, 3)
        self.assertEqual(progress_events[0], (0, 3))
        self.assertEqual(progress_events[-1], (3, 3))


if __name__ == "__main__":
    unittest.main()
