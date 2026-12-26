"""Generate UTF-8 SRT subtitles (EN / HI / MR) and optional narration WAV audio from a validated spec JSON.

Offline stub mode (default, zero paid APIs, creates valid silent WAV track + accurate SRTs):
    python workflow/scripts/generate_tts_and_subs.py --spec workflow/examples/hydraulic_press_loto.json --provider stub

Other providers (require separate package install & account/terms review):
    --provider edge-tts      # FREE unofficial Edge endpoint — NON-COMMERCIAL / prototyping ONLY!
    --provider google-cloud  # Official paid/free-tier WaveNet/Neural2/Chirp commercial rights
    --provider azure         # Official Azure AI Speech F0/PayG commercial rights
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
import wave
from pathlib import Path


def fmt_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hrs, rem = divmod(ms_total, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def write_srt(segments: list[dict], out_path: Path) -> None:
    lines: list[str] = []
    for idx, seg in enumerate(segments, start=1):
        lines.append(str(idx))
        lines.append(f"{fmt_srt_time(seg['start_sec'])} --> {fmt_srt_time(seg['end_sec'])}")
        lines.append(seg["text"].strip())
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def write_silent_wav(out_path: Path, duration_sec: float, sample_rate: int = 24000) -> None:
    num_frames = max(sample_rate, int(round(duration_sec * sample_rate)))
    silence = struct.pack("<h", 0) * 1024
    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        remaining = num_frames
        while remaining > 0:
            chunk = min(1024, remaining)
            wf.writeframes(silence[: chunk * 2])
            remaining -= chunk


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate EN/HI/MR SRT subtitles and optional narration audio.")
    parser.add_argument("--spec", type=Path, required=True, help="Path to validated machine safety JSON spec.")
    parser.add_argument("--out-dir", type=Path, default=Path("workflow/output/audio"))
    parser.add_argument(
        "--provider",
        choices=["stub", "edge-tts", "google-cloud", "azure"],
        default="stub",
        help="TTS backend. Use 'stub' for offline testing; paid cloud APIs for commercial deliverables.",
    )
    parser.add_argument("--langs", nargs="+", default=["en", "hi", "mr"])
    args = parser.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    args.out_dir.mkdir(parents=True, exist_ok=True)

    if args.provider == "edge-tts":
        print(
            "[LICENSE WARNING] rany2/edge-tts connects to Microsoft Edge's consumer Read Aloud endpoint.\n"
            "Do NOT use edge-tts output for paid commercial client deliverables without official licensing.\n"
            "Switch to Google Cloud TTS, Azure AI Speech, Sarvam AI, ElevenLabs Paid, or Indic Parler-TTS (Apache 2.0).",
            file=sys.stderr,
        )

    tracks = spec.get("narration_tracks", {})
    for lang in args.langs:
        if lang not in tracks:
            print(f"[SKIP] Language '{lang}' not present in spec.")
            continue
        track = tracks[lang]
        segments = track["segments"]
        srt_path = args.out_dir / f"subs_{lang}.srt"
        write_srt(segments, srt_path)
        total_dur = max(seg["end_sec"] for seg in segments) + 1.0
        wav_path = args.out_dir / f"narration_{lang}.wav"

        if args.provider == "stub":
            write_silent_wav(wav_path, total_dur)
            print(f"[OK] {lang}: wrote {srt_path.name} ({len(segments)} cues) + offline stub {wav_path.name} ({total_dur:.1f}s)")
        elif args.provider == "edge-tts":
            print(
                f"[TEMPLATE] {lang}: wrote {srt_path.name}. To synthesize prototype audio run:\n"
                f"  pip install edge-tts\n"
                f"  edge-tts --voice <en-IN-NeerjaNeural|hi-IN-SwaraNeural|mr-IN-AarohiNeural> "
                f"--text \"<joined script>\" --write-media {wav_path}"
            )
        elif args.provider == "google-cloud":
            print(
                f"[TEMPLATE] {lang}: wrote {srt_path.name}. Configure GOOGLE_APPLICATION_CREDENTIALS and call "
                f"google.cloud.texttospeech (locale={track['locale']}, WaveNet/Neural2) -> {wav_path}"
            )
        elif args.provider == "azure":
            print(
                f"[TEMPLATE] {lang}: wrote {srt_path.name}. Configure AZURE_SPEECH_KEY + REGION and call "
                f"azure.cognitiveservices.speech (locale={track['locale']}) -> {wav_path}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
