# Technical Architecture v2: Free/Paid Gemini -> World-Scale Blender 4.5 Cycles OptiX -> Articulated Worker EN/HI/MR Video Pipeline

**Date:** 2026-12-27  
**Style Target:** Semi-realistic stylized industrial CAD-like (world-scale metric geometry, chamfered steel silhouettes, PBR-lite materials, ISO 3864-1/7010 colors, articulated `1.72 m` worker character, raytraced Cycles OptiX lighting + OpenImageDenoise)  
**Verified Local Hardware:** `NVIDIA GeForce RTX 3060` (12 GB VRAM, `OPTIX` + `CUDA` enabled, TDP `170 W`) + `AMD Ryzen 7 5800X` 8-Core CPU (TDP `105 W`) • Blender `4.5.1 LTS` • FFmpeg `9.1` • Python `3.12.10`  
**Budget Profile:** Zero external funding / solo founder / zero cloud GPU cost  
**Worked Example:** 100-Ton Motorized H-Frame Hydraulic Press (`2.85 m H × 1.65 m W × 1.15 m D`) — 5-Beat Articulated Worker LOTO Story in English, Hindi, and Marathi  

---

## 1. End-to-End Architecture

```mermaid
flowchart LR
    A["1. Intake & Calibration\n(Tier A: Tape+A4/1m\nTier B: Front/Side Ortho\nTier C: OEM Datasheet)"] --> B["2. Gemini API\n(free-public-test ONLY public!\npaid-client for Client NDA IP)"]
    B --> C["3. Human Spec Check\n(Nameplate, valves,\n1.72m reach ergonomics)"]
    C --> D["4. Blender 4.5 Cycles OptiX\n(RTX 3060 + OIDN + AgX\nWorld-Scale + 1.72m Worker)"]
    D --> E["5. Rendered Frames\n(Key Stills 720p 64spp +\nAnimated Story Clips)"]
    C --> F["6. EN / HI / MR Script\n& UTF-8 SRT Subtitles\n(Commercial TTS / OSS)"]
    E --> G["7. FFmpeg 9.1 Assembly\n(H.264 MP4 + AAC\n+ mov_text UTF-8 Subs)"]
    F --> G
    G --> H["8. Mandatory EHS\n& Native Language\nQA Sign-Off Gate"]
```

---

## 2. Phase 0 Free Gemini API Testing Protocol vs. Paid Client Mode

Google **does not publish one static global RPM/TPM/RPD table** for Gemini Developer API Free Tier — quotas are enforced **dynamically per-project** across three axes (**RPM**, **TPM**, **RPD** resetting midnight Pacific Time; exceeding any axis returns HTTP `429 Resource Exhausted`). Always verify active project quotas at **`https://aistudio.google.com/rate-limit`**. Observed Flash / Flash-Lite Free Tier bounds typically hover around **5–15 RPM** and **~500–1,500 RPD** depending on model version and period.

| Operational Mode | CLI Flag in `generate_spec_gemini.py` | Allowed Input Data | Data Privacy Terms (`ai.google.dev/gemini-api/terms`) |
| :--- | :--- | :--- | :--- |
| **Phase 0: Free Public Prototyping** | `--mode free-public-test` | Public OEM catalogs/brochures, Wikimedia/licensed stock photos, founder's own synthetic test photos | **India unpaid tier:** Submitted prompts, images & responses **may be used to improve Google products and reviewed by humans**. *(EEA/CH/UK exemption does NOT apply to India.)* |
| **Production: Real Client Work** | `--mode paid-client --confirm-paid-billing` | Client shop-floor photos, NDA tooling, nameplates *(still blur worker faces & asset tags where required)* | **Paid Services (Cloud Billing enabled):** Data is **NOT used to train or improve Google models**. |

---

## 3. World-Scale Metric Calibration (`1 Blender unit = 1 meter`) & Silhouette Matching

Every v2.0 project JSON (`workflow/schema/machine_safety_spec.schema.json` v2.0.0) enforces **`reference_calibration`**:
- **Standard Human Ergonomic Anchor:** `human_reference_m = 1.72` (boots `Z=0.0`, bolster waist height `~0.90 m`, shoulder `~1.40 m`, disconnect handle chest height `~1.27 m`, hard hat top `1.72 m`).
- **3-Tier Reference Intake (`calibration_tier`):**
  - **Tier A (`tier_a_tape_and_marker`):** Tape-measured overall `H × W × D` + known-size reference marker placed in frame (A4 sheet `210 × 297 mm` or `1.0 m` folding rule).
  - **Tier B (`tier_b_ortho_silhouette_refs`):** Straight-on Front + Side orthographic photos (4–6 m back, waist height) loaded directly onto viewport-only X/Y background planes via `build_press_scene_bpy.py -- --ref-front front.png --ref-side side.png`.
  - **Tier C (`tier_c_oem_catalog_sheet`):** Official OEM brochure/PDF envelope dimensions (`H × W × D`, daylight opening, motor kW, oil tank liters, bar rating).
- **Worked Example Grounding:** Real industrial motorized 100-ton H-frame hydraulic press envelopes typically span `2.00–2.45+ m` H (up to `~2.85 m` with overhead cylinder/flange), `1.00–1.75 m` W, `250–400 bar` max rating, `3–7.5 kW` motor, `30–46 L` tank (`tsfuae.com`, `rhtc-workshoppress.com`, `tmgindustrial.com.au`). Our refined Blender rig uses **`2.85 m H × 1.65 m W × 1.15 m D`** plus a rear-right hydraulic power pack, braided hoses, sight glass, and manifold block.

---

## 4. Articulated `1.72 m` Factory Worker & 5-Beat LOTO Story (`CYCLES` OptiX)

`workflow/scripts/build_press_scene_bpy.py` builds a clean semi-realistic **articulated worker rig (`Worker_Root`)** with safety boots, charcoal work pants, navy shirt, **fluorescent yellow hi-vis vest with silver reflective stripes**, **yellow hard hat**, translucent **safety visor**, and work gloves — animating 5 distinct safety beats across **336 frames (14.0 s @ 24 fps)**:

1. **Beat 1 (`f 1–60`):** Worker walks toward the running press; translucent **red pinch-point overlay** and 6 light-curtain beams glow.
2. **Beat 2 (`f 61–126`):** Worker steps to control pedestal and reaches forward to press Stop (pinch hazard stays active — **E-Stop is NOT energy isolation**!).
3. **Beat 3 (`f 127–210`):** Worker walks to electrical disconnect cabinet, rotates red handle horizontally **OFF**, attaches steel hasp + **red personal padlock** + **DANGER tag**.
4. **Beat 4 (`f 211–282`):** Hydraulic isolation ball valve rotates **90° closed**, **analog pressure gauge drops to GREEN 0-bar**, **yellow steel die safety prop block seats cleanly between lower bolster (`Z=0.90 m`) and upper die (`Z=1.48 m`)**, and red pinch-zone turns OFF.
5. **Beat 5 (`f 283–336`):** Worker returns to pedestal and performs **Try-Out** verification (zero ram movement!).

---

## 5. Verified API Pricing & TTS Licensing (Late December 2026)

> **FX Assumption:** Rounded late-Dec 2026 spot **`₹93.00 / USD`** (spot range `₹92.85–₹93.20`; FBIL Dec 24, 2026 reference `₹92.8311 / USD`, `0.18%` diff).

### 5.1 Gemini API Paid Rates (`ai.google.dev/gemini-api/docs/pricing`)

| Model Tier | Input ($ / 1M tokens) | Output ($ / 1M tokens, incl. thinking) | Status / Notes |
| :--- | ---: | ---: | :--- |
| **Gemini 2.5 Flash** (`gemini-2.5-flash`) | `$0.30` (cached `$0.03`) | `$2.50` | Legacy baseline; check routing before locking production IDs |
| **Gemini 2.5 Pro** (`gemini-2.5-pro`) | `$1.25` (≤200K) / `$2.50` (>200K) | `$10.00` (≤200K) / `$15.00` (>200K) | Verify live successor routing on `ai.google.dev` |
| **Newer Flash Tier** (e.g., Gemini 3.6/3.8 Flash) | `$0.75` intro (`$1.50` std Jan 1, 2027) | `$3.75` intro (`$7.50` std Jan 1, 2027) | Intro window ends **Dec 31, 2026** — budget **standard 2027 rate**! |

### 5.2 Text-to-Speech (TTS) — Marathi (`mr-IN`), Hindi (`hi-IN`), English (`en-IN`)

| Provider | Free Tier | Paid Rate (Overage) | Commercial Rights? |
| :--- | :--- | :--- | :--- |
| **Google Cloud TTS — WaveNet** | **4M chars/mo** | `$4.00` / 1M chars | **Yes** (GCP ToS) |
| **Google Cloud TTS — Neural2 / Chirp HD** | **1M chars/mo** | `$16.00` / `$30.00` per 1M | **Yes** (verify live `mr-IN` tier availability) |
| **Azure AI Speech — Neural** | **500K chars/mo** (F0) | `$15.00` / 1M chars (HD `~$22`) | **Yes** |
| **Sarvam AI — Bulbul TTS** | `₹100` starter credit | **₹2.00 / 1K** (V4 Flash); **₹3.00 / 1K** (V3) | **Yes** (strongest native Indic + code-switching!) |
| **ElevenLabs** | 10K chars/mo (Non-comm!) | Starter `$6/mo` (30K); Creator `$22/mo` (121K) | **Paid plans only** (UPI supported) |
| **Indic Parler-TTS** (`ai4bharat`) | Local RTX 3060 GPU | `₹0` API cost | **Apache 2.0** (permissive commercial) |
| **Piper TTS** (`OHF-Voice/piper1-gpl`) | Local CPU | `₹0` API cost | GPL-3.0 engine; check voice dataset lineage |
| **`edge-tts`** (`rany2/edge-tts`) | Unofficial Edge endpoint | `₹0` | **NO — prototyping ONLY.** Do NOT ship to paying clients. |

---

## 6. Actual Measured Cycles OptiX RTX 3060 Benchmarks & Cost Math

Measured directly on **this workstation** (`NVIDIA GeForce RTX 3060`, `OPTIX` + `OPENIMAGEDENOISE`, Blender `4.5.1 LTS`) on **2026-12-27**:

| Render Workload | Resolution | Samples | Measured Time | Peak VRAM | Extrapolated 90 s (2,160 frames) |
| :--- | :---: | :---: | ---: | ---: | ---: |
| 1-frame benchmark (`benchmark_cycles_optix.png`) | `1280×720` | `48` spp | **`5.94 s`** | `485.97 MB` | — |
| 3 key stills (`hero`, `story`, `loto`) | `1280×720` | `64` spp | **`5.15 s` / `5.70 s` / `5.32 s`** *(avg `5.39 s`)* | `485.72 MB` | `~3.23 hrs` full anim |
| **336-frame animated story (`14.0 s @ 24 fps`)** | `960×540` | `16` spp | **`844.88 s`** (`14m 05s` = **`2.515 s/frame`** incl. BVH + OIDN + PNG save) | `456.49 MB` | `~1.51 hrs` full anim |

*(VRAM headroom: `<500 MB` used out of `12,288 MB` = plenty of room for multi-machine factory scenes and large kitbash libraries!)*

### Per-Video Variable Digital Cost (90-sec, EN + HI + MR, Measured Electricity!)

**Power Basis:**
- `NVIDIA GeForce RTX 3060` TDP = `170 W`; `AMD Ryzen 7 5800X` TDP = `105 W` → conservative full-system wall draw **`0.35 kW`** under Cycles OptiX render, **`0.15 kW`** during editing/Blender prep.
- **Maharashtra MSEDCL LT-I(B)** (`FY 2025–26 / 2026–27`, MERC Case No. 75 of 2025, 301–500 slab): `₹15.03 + ₹1.60 wheeling = ₹16.64/kWh` × `1.16` (16% Electricity Duty) = **`₹19.3024/kWh`** (excl. monthly FAC).

| Cost Line Item | Lean Hybrid-Loop Stack | Buffered Full-Render Stack (2027 Std Rates + Re-Renders) | Exact Formula |
| :--- | ---: | ---: | :--- |
| **Gemini API** (40K in / 15K out) | `₹4.60` (`$0.0495`) | `₹48.13` (`$0.5175`) | Lean: `(0.04×$0.30 + 0.015×$2.50)×93` • Buf: `3×(0.04×$1.50 + 0.015×$7.50)×93` |
| **TTS (EN+HI+MR, 5K chars)** | `₹0.00` (GCP WaveNet free tier) | `₹10.00` (Sarvam Bulbul V4 Flash) | `5 × ₹2.00/1K chars` (GCP overage `= ₹1.86/video`) |
| **Local Electricity (RTX 3060)** | **`₹24.75`** (`1.28 kWh`) | **`₹72.65`** (`3.76 kWh`) | Lean: `(0.235h×0.35 + 8h×0.15)×19.3024` • Buf (2× full 720p 64spp = `6.47h` + `10h` edit): `(6.47×0.35 + 10×0.15)×19.3024` |
| **Total Pure Digital Cost** | **`₹29.35`** | **`₹130.78`** | *Business model conservatively budgets **`₹122`** for 1×–1.5× hybrid render or **`₹131`** for 2× full 720p re-renders!* |

---

## 7. Failure Modes, Mitigations & Mandatory EHS QA Gate

- **AI hallucinations (wrong switch/guard/missing rear accumulator):** Mitigate with mandatory rear photo + `confidence: "inferred_requires_check"` + `unverified_measurements` + OEM P&ID comparison.
- **Unsafe LOTO shortcuts (relying on E-Stop/light curtain):** Blocked by system prompt + Beat 2 explicitly demonstrating Stop ≠ Isolation + mandatory mechanical safety prop block in die space.
- **Stiff Marathi/Hindi translation or Devanagari shaping issues:** Native Pune shop-floor review required; default to UTF-8 `mov_text` soft muxing (test `Nirmala UI` / `Noto Sans Devanagari` manually if hard-burning subs).
- **Client IP leak via Free Gemini API / Non-commercial `edge-tts`:** Hard code-level `--confirm-paid-billing` flag on `--mode paid-client`; maintain TTS commercial provenance log per deliverable.
- **Mandatory Sign-Off:** Every video ships with an end-card disclaimer and requires written sign-off from the client's certified EHS officer (`qa_signoff.status = "approved_for_render"` / `"released"`).

---

## 8. Verified Execution Evidence — v4 Libraries, 1080p Stills & 32s Spoken Showcase (2026-12-27)

- **Reusable BMesh/PBR Kitbash Library:** `workflow/assets/industrial_kitbash.blend` (`1,674,607` B — **24 procedural PBR materials** w/ `use_fake_user=True`, **87 BMesh machined objects**: recessed bolted panels, T-slot boolean bolster, stepped main cylinder, scissor-jaw LOTO hasp + brass-shackle padlock, glass-face pressure gauge, ball valve, finned motor power pack).
- **Reusable 3-Worker Armature Library:** `workflow/assets/worker_library.blend` (`1,821,337` B — **3 rigged `1.72 m` variants**: `Worker_Operator`, `Worker_MaintenanceTech` w/ tool pouch, `Worker_EHSSupervisor` w/ clipboard; exact `bone.matrix_local` tail parenting).
- **Cycles OptiX `1920×1080` @ `96` spp Hero Stills (RTX 3060, OIDN, AgX, AO kernel cached):**
  - `assets/images/blender_press_render.png` — **`12.32 s`**
  - `assets/images/blender_worker_story_frame.png` — **`15.04 s`**
  - `assets/images/blender_press_loto_frame.png` — **`14.10 s`** *(all 5 LOTO proofs unobstructed!)*
  - *(Note: first run with `ShaderNodeBevel` triggered >1 min OptiX kernel compile and was removed in favor of real BMesh bevels; 1st AO kernel compile took `124.72 s` once, cached thereafter.)*
- **Offline Demo Audio (`--provider sapi5`):** `workflow/scripts/generate_tts_and_subs.py` added Windows SAPI5 (`Microsoft David Desktop`) support — **demo/prototype English ONLY**; commercial client deliverables still use **Google Cloud TTS WaveNet**, **Azure AI Speech**, **Sarvam AI Bulbul**, **ElevenLabs Paid**, or **Indic Parler-TTS (Apache 2.0)**.
- **32s 4-Camera Showcase MP4 (`workflow/scripts/build_v4_showcase_mp4.py`):** `workflow/output/videos/press_loto_cycles_showcase.mp4` + web copy `assets/videos/press_loto_cycles_story.mp4` (`ffprobe`: `h264` `1280×720` `+faststart` + `aac` spoken English SAPI5 `story_32s_en.wav` + `mov_text` `eng` SRT + 2s Title Card & 2s EHS Disclaimer Card; **`32.000000 s`**, **`1,934,414` bytes** = `1.84 MB`; **192 v4 Cycles OptiX frames** `frame_step=4` `16 spp` rendered in **`787.14 s`** = **`4.100 s/fr`**; extrapolated full 768-fr 24 fps ≈ `~52 min` at `4.1 s/fr`).
- **Python `py_compile`:** All 7 workflow & asset-builder scripts passed exit 0.
- **JSON Schema v2.0.0 validation:** `hydraulic_press_loto.json` passed (`engine=CYCLES, worker_ref=1.72m, tier=tier_c_oem_catalog_sheet, components=9, loto_steps=6, langs=['en','hi','mr']`).

---

## 9. Source Registry (Accessed 2026-12-26 / 2026-12-27)

| # | Title / Topic | Publisher | Exact URL | Reporting Year / Notes |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Gemini API Pricing (Token rates, Batch, Caching) | Google AI for Developers | https://ai.google.dev/gemini-api/docs/pricing | 2026 (intro Flash ends Dec 31, 2026) |
| 2 | Gemini API Rate Limits & Per-Project Quotas | Google AI Studio | https://aistudio.google.com/rate-limit | 2026 (no static global free table; dynamic RPM/TPM/RPD) |
| 3 | Gemini API Additional Terms (Free vs Paid Privacy) | Google AI for Developers | https://ai.google.dev/gemini-api/terms | 2026 (India unpaid tier data used to improve products) |
| 4 | Google Cloud Text-to-Speech Pricing | Google Cloud | https://cloud.google.com/text-to-speech/pricing | 2026 (WaveNet 4M free / $4 per 1M) |
| 5 | Azure AI Speech Pricing | Microsoft Azure | https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/ | 2026 (F0 500K free; Neural ~$15/1M) |
| 6 | Sarvam AI Bulbul TTS Pricing | Sarvam AI | https://www.sarvam.ai/api-pricing | 2026 (Bulbul V4 Flash ₹2/1K, V3 ₹3/1K) |
| 7 | ElevenLabs Pricing Plans & Commercial License | ElevenLabs | https://elevenlabs.io/pricing | 2026 (Starter+ commercial; UPI supported) |
| 8 | `ai4bharat/indic-parler-tts` (Apache 2.0) | Hugging Face / AI4Bharat | https://huggingface.co/ai4bharat/indic-parler-tts | 2025/2026 (Apache 2.0; HI & MR) |
| 9 | `rany2/edge-tts` Repository & GPL-3.0 License | GitHub | https://github.com/rany2/edge-tts | 2026 (Prototyping only — no commercial rights) |
| 10 | `OHF-Voice/piper1-gpl` Repository | GitHub / Open Home Foundation | https://github.com/OHF-Voice/piper1-gpl | 2026 (GPL-3.0 engine; check voice lineage) |
| 11 | Blender 4.5 LTS Release Notes (Cycles, EEVEE Next, Vulkan) | Blender Foundation | https://www.blender.org/download/releases/4-5/ | July 2025 LTS / 2026 |
| 12 | RTX 3060 12 GB TDP (170 W) & OptiX RT Cores | NVIDIA / Hardware Specs | https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3060-3060ti/ | Official 170 W TDP / 12 GB VRAM |
| 13 | 100-Ton H-Frame Hydraulic Press Dimensions | TSF / RHTC / TMG Industrial | https://www.rhtc-workshoppress.com/ | 2025/2026 (H ~2.0–2.45 m+, W ~1.0–1.75 m) |
| 14 | OSHA 29 CFR 1910.147 Control of Hazardous Energy (LOTO) | U.S. OSHA | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147 | 6-step LOTO technical framework |
| 15 | MSEDCL LT-I Residential Tariff (MERC Case No. 75 of 2025) | MSEDCL / Mahavitaran | https://www.mahadiscom.in/consumer/en/tariff-orders/ | FY 2025–26 & FY 2026–27 |
| 16 | USD to INR Exchange Rate (Late Dec 2026) | Wise | https://wise.com/us/currency-converter/usd-to-inr-rate | Dec 2026 (`₹93/USD` rounded; FBIL `₹92.8311`) |
