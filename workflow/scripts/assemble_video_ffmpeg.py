"""Assemble rendered Blender images/frames + narration audio + EN/HI/MR subtitles using FFmpeg 9.1.

Examples (Windows PowerShell):
    python workflow/scripts/assemble_video_ffmpeg.py --mode stills --lang mr --dry-run
    python workflow/scripts/assemble_video_ffmpeg.py --mode stills --lang en --run
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent


def build_command(args: argparse.Namespace) -> list[str]:
    out_mp4 = args.out_dir / f"hydraulic_press_loto_{args.lang}.mp4"
    audio_wav = args.audio_dir / f"narration_{args.lang}.wav"
    srt_path = args.audio_dir / f"subs_{args.lang}.srt"

    has_subs = srt_path.exists() and args.soft_subs
    sub_input_idx = 3 if args.mode == "stills" else 2

    if args.mode == "stills":
        cmd = [
            "ffmpeg",
            "-y",
            "-loop",
            "1",
            "-t",
            str(args.stills_half_sec),
            "-i",
            str(args.hero_png),
            "-loop",
            "1",
            "-t",
            str(args.stills_half_sec),
            "-i",
            str(args.loto_png),
            "-i",
            str(audio_wav),
        ]
        if has_subs:
            cmd.extend(["-i", str(srt_path)])
        cmd.extend(
            [
                "-filter_complex",
                "[0:v]scale=1280:720,format=yuv420p[v0];[1:v]scale=1280:720,format=yuv420p[v1];[v0][v1]concat=n=2:v=1:a=0[vout]",
                "-map",
                "[vout]",
                "-map",
                "2:a",
            ]
        )
    else:
        pattern = str(args.frames_dir / "frame_%04d.png")
        cmd = [
            "ffmpeg",
            "-y",
            "-framerate",
            str(args.fps),
            "-i",
            pattern,
            "-i",
            str(audio_wav),
        ]
        if has_subs:
            cmd.extend(["-i", str(srt_path)])
        cmd.extend(["-map", "0:v", "-map", "1:a"])

    if has_subs:
        cmd.extend(["-map", f"{sub_input_idx}:s", "-c:s", "mov_text"])
        lang_iso3 = {"en": "eng", "hi": "hin", "mr": "mar"}.get(args.lang, "eng")
        cmd.extend(["-metadata:s:s:0", f"language={lang_iso3}"])

    cmd.extend(
        [
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-t",
            str(args.stills_half_sec * 2 if args.mode == "stills" else args.max_sec),
            str(out_mp4),
        ]
    )
    return cmd


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or execute FFmpeg assembly command for safety video.")
    parser.add_argument("--mode", choices=["stills", "sequence"], default="stills")
    parser.add_argument("--lang", choices=["en", "hi", "mr"], default="en")
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--stills-half-sec", type=int, default=45)
    parser.add_argument("--max-sec", type=int, default=90)
    parser.add_argument("--hero-png", type=Path, default=ROOT_DIR / "assets" / "images" / "blender_press_render.png")
    parser.add_argument("--loto-png", type=Path, default=ROOT_DIR / "assets" / "images" / "blender_press_loto_frame.png")
    parser.add_argument("--frames-dir", type=Path, default=ROOT_DIR / "workflow" / "output" / "frames")
    parser.add_argument("--audio-dir", type=Path, default=ROOT_DIR / "workflow" / "output" / "audio")
    parser.add_argument("--out-dir", type=Path, default=ROOT_DIR / "workflow" / "output" / "videos")
    parser.add_argument("--soft-subs", action="store_true", default=True, help="Mux UTF-8 SRT as mov_text track.")
    parser.add_argument("--dry-run", action="store_true", help="Print command without executing.")
    parser.add_argument("--run", action="store_true", help="Execute FFmpeg command.")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    cmd = build_command(args)

    print("FFmpeg command:")
    print("  " + " ".join(shlex.quote(part) for part in cmd))

    if args.dry_run or not args.run:
        print("\n[INFO] Dry-run mode — pass --run to execute FFmpeg.")
        return 0

    result = subprocess.run(cmd, check=False)
    if result.returncode != 0:
        print(f"[FAIL] FFmpeg exited with code {result.returncode}", file=sys.stderr)
        return result.returncode
    print("[OK] Video assembly complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
