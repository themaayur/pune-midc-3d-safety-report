# Starter Pipeline v2: Free/Paid Gemini -> World-Scale Blender 4.5 Cycles OptiX -> Articulated Worker LOTO Video

Zero-funding, local-GPU starter pipeline for **semi-realistic stylized industrial CAD-like** EHS training videos — upgraded to **world-scale metric modeling (`1 unit = 1 m`)**, an **articulated `1.72 m` factory worker rig**, **5-beat LOTO story animation**, and **Blender 4.5 Cycles OptiX (`NVIDIA GeForce RTX 3060`) + OpenImageDenoise**.

## Verified Workstation Hardware

- **GPU:** `NVIDIA GeForce RTX 3060` (`OPTIX` + `CUDA` enabled, 12 GB VRAM)
- **CPU:** `AMD Ryzen 7 5800X 8-Core Processor`
- **Blender:** `4.5.1 LTS` (`C:\Program Files\Blender Foundation\Blender 4.5\blender.exe`)
- **Python:** `3.12.10` (`C:\Users\THEMAAYUR\AppData\Local\Programs\Python\Python312\python.exe`)
- **FFmpeg:** `9.1` on `PATH`

## Step-by-Step Windows PowerShell Commands

### 1. Syntax-check all Python scripts

```powershell
$py = "C:\Users\THEMAAYUR\AppData\Local\Programs\Python\Python312\python.exe"
& $py -m py_compile workflow\scripts\generate_spec_gemini.py workflow\scripts\build_press_scene_bpy.py workflow\scripts\generate_tts_and_subs.py workflow\scripts\assemble_video_ffmpeg.py
```

### 2. Validate the v2.0 world-scale JSON spec (offline, no API key needed)

```powershell
& $py workflow\scripts\generate_spec_gemini.py --validate-only workflow\examples\hydraulic_press_loto.json
```

**Phase 0 — Free Gemini API test (public OEM / synthetic photos ONLY — NEVER client NDA photos!):**

```powershell
& $py -m pip install google-genai pydantic
$env:GEMINI_API_KEY = "YOUR_FREE_TIER_KEY"
& $py workflow\scripts\generate_spec_gemini.py --mode free-public-test --calibration-tier tier_c_oem_catalog_sheet --images public_press.jpg --out workflow\output\test_spec.json
```

**Client Production — Paid Tier Gemini API (Cloud Billing enabled so client IP is NOT used for training):**

```powershell
$env:GEMINI_API_KEY = "YOUR_PAID_TIER_KEY"
& $py workflow\scripts\generate_spec_gemini.py --mode paid-client --confirm-paid-billing --calibration-tier tier_a_tape_and_marker --images front.jpg side.jpg rear.jpg --out workflow\output\client_spec.json
```

### 3. Build Reusable `.blend` Libraries & Render v4 Cycles OptiX (RTX 3060)

```powershell
# (a) Build reusable BMesh/PBR kitbash & 3-worker armature libraries (run once, reuse across projects!):
$bl = "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
& $bl --background --python workflow\assets\build_kitbash_library.py
& $bl --background --python workflow\assets\build_worker_library.py

# (b) Render 3x 1920x1080 @ 96 spp Cycles OptiX hero stills (~12–15 s/frame once kernels cached):
& $bl --background --python workflow\scripts\build_press_scene_bpy.py -- --stills-only --still-samples 96

# (c) Render 4-camera 32s story sequence (frame_step=4 for fast draft, 1 for full 24fps):
& $bl --background --python workflow\scripts\build_press_scene_bpy.py -- --render-story --story-samples 16 --frame-step 4

# Optional: load real straight-on silhouette reference planes onto X/Y axes inside .blend:
& $bl --background --python workflow\scripts\build_press_scene_bpy.py -- --ref-front path\to\front.png --ref-side path\to\side.png
```

### 4. Generate EN / HI / MR SRT subtitles + offline demo WAV narration

```powershell
& $py workflow\scripts\generate_tts_and_subs.py --spec workflow\examples\hydraulic_press_loto.json --provider stub --out-dir workflow\output\audio
# Free offline spoken English DEMO voice (Windows SAPI5 — NOT for HI/MR or commercial final masters!):
& $py workflow\scripts\generate_tts_and_subs.py --spec workflow\examples\hydraulic_press_loto.json --provider sapi5 --langs en --voice "Microsoft David Desktop" --out-dir workflow\output\audio_v4
```

> **Licensing note:** Commercial deliverables must use **Google Cloud TTS**, **Azure AI Speech**, **Sarvam AI (Bulbul)**, **ElevenLabs Paid**, or self-hosted **Indic Parler-TTS (Apache 2.0)** — do NOT ship `edge-tts` audio to paying clients.

### 5. Assemble MP4 with FFmpeg 9.1

```powershell
# Still-frame 90s Marathi-subtitled preview:
& $py workflow\scripts\assemble_video_ffmpeg.py --mode stills --lang mr --run

# Animated Cycles story sequence (960x540 or 1280x720 @ 24fps):
& $py workflow\scripts\assemble_video_ffmpeg.py --mode sequence --lang en --fps 24 --max-sec 14 --frames-dir workflow\output\story_frames --run
```

## Safety Disclaimer

Every output is an **illustrative training visual** and must be reviewed and signed off by the client's certified EHS officer against the physical machine's OEM manual before shop-floor deployment.
