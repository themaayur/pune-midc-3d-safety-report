"""Mux the 192 rendered v4 Cycles OptiX frames (step=4 -> 32s 4-camera story)
with real spoken Windows SAPI5 English narration + Title Card + EHS Disclaimer Card
into both:
  - d:/Project 3D/workflow/output/videos/press_loto_cycles_showcase.mp4
  - d:/Project 3D/assets/videos/press_loto_cycles_story.mp4  (web faststart <8 MB)
"""

from __future__ import annotations

import glob
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FRAMES_GLOB = str(ROOT / "workflow" / "output" / "v4_frames" / "frame_*.png")
SEQ_DIR = ROOT / "workflow" / "output" / "v4_seq"
AUDIO_DIR = ROOT / "workflow" / "output" / "audio_v4"
WAV = AUDIO_DIR / "story_32s_en.wav"
OUT_FULL = ROOT / "workflow" / "output" / "videos" / "press_loto_cycles_showcase.mp4"
OUT_WEB = ROOT / "assets" / "videos" / "press_loto_cycles_story.mp4"


def run(cmd: list[str]) -> None:
    print("RUN:", " ".join(cmd[:6]), "...")
    res = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed ({res.returncode}):\n{res.stderr}")


def main() -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FULL.parent.mkdir(parents=True, exist_ok=True)
    OUT_WEB.parent.mkdir(parents=True, exist_ok=True)

    files = sorted(glob.glob(FRAMES_GLOB))
    if not files:
        raise RuntimeError(f"No frames found at {FRAMES_GLOB}")

    if SEQ_DIR.exists():
        shutil.rmtree(SEQ_DIR)
    SEQ_DIR.mkdir(parents=True, exist_ok=True)
    for idx, fp in enumerate(files, start=1):
        shutil.copyfile(fp, SEQ_DIR / f"s_{idx:04d}.png")

    title_mp4 = AUDIO_DIR / "title.mp4"
    anim_mp4 = AUDIO_DIR / "anim_raw.mp4"
    end_mp4 = AUDIO_DIR / "disclaimer.mp4"
    concat_txt = AUDIO_DIR / "concat.txt"

    font_opt = "fontfile='C\\:/Windows/Fonts/segoeui.ttf':" if Path("C:/Windows/Fonts/segoeui.ttf").exists() else ""

    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", "color=c=#0f172a:s=1280x720:d=2:r=24",
        "-vf",
        (
            f"drawtext={font_opt}text='100-Ton Hydraulic Press - LOTO Safety (v4 Cycles)':"
            "fontcolor=#f8fafc:fontsize=38:x=(w-text_w)/2:y=(h-text_h)/2-24,"
            f"drawtext={font_opt}text='Blender 4.5 OptiX  |  BMesh Kitbash  |  1.72 m Armature Rig':"
            "fontcolor=#f59e0b:fontsize=22:x=(w-text_w)/2:y=(h-text_h)/2+28"
        ),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24", str(title_mp4),
    ])

    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", "color=c=#0f172a:s=1280x720:d=2:r=24",
        "-vf",
        (
            f"drawtext={font_opt}text='MANDATORY EHS SIGN-OFF DISCLAIMER':"
            "fontcolor=#dc2626:fontsize=34:x=(w-text_w)/2:y=(h-text_h)/2-26,"
            f"drawtext={font_opt}text='Illustrative training visual only. Verify all LOTO points with a certified EHS officer.':"
            "fontcolor=#cbd5e1:fontsize=21:x=(w-text_w)/2:y=(h-text_h)/2+24"
        ),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24", str(end_mp4),
    ])

    fps_in = len(files) / 28.0
    run([
        "ffmpeg", "-y",
        "-framerate", f"{fps_in:.4f}",
        "-i", str(SEQ_DIR / "s_%04d.png"),
        "-vf", "fps=24,scale=1280:720,format=yuv420p",
        "-c:v", "libx264", "-crf", "20", "-r", "24", "-t", "28", str(anim_mp4),
    ])

    # Create clean 32s SRT aligned to spoken narration
    srt_path = AUDIO_DIR / "story_32s_en.srt"
    srt_path.write_text(
        "1\n00:00:00,400 --> 00:00:07,200\nWarning: A 100-ton hydraulic press delivers massive crushing force. Never rely on Stop or light curtain alone.\n\n"
        "2\n00:00:07,600 --> 00:00:15,500\nStep 1: Turn main electrical disconnect OFF. Attach steel hasp, personal red padlock, and DANGER tag.\n\n"
        "3\n00:00:16,000 --> 00:00:23,500\nStep 2: Close the hydraulic isolation valve until the pressure gauge reads ZERO bar.\n\n"
        "4\n00:00:24,000 --> 00:00:31,600\nStep 3: Insert the yellow mechanical die safety block firmly. Verify zero motion. One person, one lock, one key.\n",
        encoding="utf-8",
    )

    concat_txt.write_text(
        f"file '{title_mp4.as_posix()}'\nfile '{anim_mp4.as_posix()}'\nfile '{end_mp4.as_posix()}'\n",
        encoding="utf-8",
    )

    run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-i", str(WAV),
        "-i", str(srt_path),
        "-map", "0:v", "-map", "1:a", "-map", "2:s",
        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
        "-movflags", "+faststart",
        "-t", "32",
        str(OUT_FULL),
    ])

    shutil.copyfile(OUT_FULL, OUT_WEB)
    print(f"[OK] Built {OUT_FULL} ({OUT_FULL.stat().st_size:,} B) & copied to {OUT_WEB} ({OUT_WEB.stat().st_size:,} B) from {len(files)} Cycles frames.")


if __name__ == "__main__":
    main()
