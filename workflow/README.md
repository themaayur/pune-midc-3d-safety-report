# Starter Pipeline: Photo -> Gemini Spec -> Blender 4.5 -> EN/HI/MR Safety Video

Zero-funding, local-GPU starter pipeline for **semi-realistic stylized industrial CAD-like** EHS training videos (worked example: **100-Ton Hydraulic Press Pinch-Point & LOTO**, localized in **English, Hindi, and Marathi**).

## Prerequisites (Verified on This Workstation)

- Python 3.12: `C:\Users\THEMAAYUR\AppData\Local\Programs\Python\Python312\python.exe`
- Blender 4.5.1 LTS: `C:\Program Files\Blender Foundation\Blender 4.5\blender.exe`
- FFmpeg 9.1 on `PATH`

## Folder Layout

```text
workflow/
├── README.md
├── schema/machine_safety_spec.schema.json
├── prompts/
│   ├── gemini_vision_to_spec.md
│   └── gemini_script_and_loto.md
├── examples/hydraulic_press_loto.json
├── scripts/
│   ├── generate_spec_gemini.py
│   ├── build_press_scene_bpy.py
│   ├── generate_tts_and_subs.py
│   └── assemble_video_ffmpeg.py
└── output/   (created automatically on run)
```

## Step-by-Step Windows PowerShell Commands

### 1. Syntax-check all Python scripts

```powershell
$py = "C:\Users\THEMAAYUR\AppData\Local\Programs\Python\Python312\python.exe"
& $py -m py_compile workflow\scripts\generate_spec_gemini.py workflow\scripts\build_press_scene_bpy.py workflow\scripts\generate_tts_and_subs.py workflow\scripts\assemble_video_ffmpeg.py
```

### 2. Validate the worked JSON spec (offline, no API key needed)

```powershell
& $py workflow\scripts\generate_spec_gemini.py --validate-only workflow\examples\hydraulic_press_loto.json
```

*(Optional — live Gemini API call once Cloud Billing / Paid Tier is enabled for confidential client photos):*

```powershell
& $py -m pip install google-genai pydantic
$env:GEMINI_API_KEY = "YOUR_PAID_TIER_KEY"
& $py workflow\scripts\generate_spec_gemini.py --images photo1.jpg photo2.jpg --confirm-paid-or-public --out workflow\output\spec.json
```

### 3. Build & render the semi-realistic hydraulic press in Blender 4.5 (EEVEE Next)

```powershell
& "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" --background --python workflow\scripts\build_press_scene_bpy.py
```

This outputs:
- `assets\images\blender_press_render.png` (1600×900 hero establishing shot with pinch-point zone)
- `assets\images\blender_press_loto_frame.png` (1600×900 LOTO disconnect padlock, DANGER tag, 0-bar gauge & yellow safety die block)
- `workflow\output\hydraulic_press_loto.blend`

To also render the full 96-frame 1280×720 animation sequence:

```powershell
& "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" --background --python workflow\scripts\build_press_scene_bpy.py -- --render-frames
```

### 4. Generate EN / HI / MR SRT subtitles + offline stub WAV narration

```powershell
& $py workflow\scripts\generate_tts_and_subs.py --spec workflow\examples\hydraulic_press_loto.json --provider stub
```

> **Licensing note**: For commercial client deliverables, use **Google Cloud TTS**, **Azure AI Speech**, **Sarvam AI (Bulbul)**, **ElevenLabs Paid**, or self-hosted **Indic Parler-TTS (Apache 2.0)** — do NOT use `edge-tts` for paid commercial audio.

### 5. Preview / run FFmpeg video assembly

```powershell
& $py workflow\scripts\assemble_video_ffmpeg.py --mode stills --lang mr --dry-run
# Add --run to produce workflow\output\videos\hydraulic_press_loto_mr.mp4
```

*(Note: For **burned-in** Devanagari Marathi/Hindi subtitles with FFmpeg `subtitles=` filter, specify a Devanagari-capable system font such as `Nirmala UI` or `Noto Sans Devanagari`. Soft `mov_text` muxing preserves UTF-8 Devanagari cleanly without shaping artifacts.)*

## Safety Disclaimer

Every output is an **illustrative training visual** and must be reviewed and signed off by the client's certified EHS officer / maintenance engineer against the physical machine's OEM manual before shop-floor deployment.
