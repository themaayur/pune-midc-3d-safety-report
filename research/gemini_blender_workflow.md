# Technical Architecture: Photo -> Gemini -> Blender 4.5 -> EN/HI/MR Safety Video Pipeline

**Date:** 2026-12-26  
**Style Target:** Semi-realistic stylized industrial CAD-like (chamfered steel silhouettes, recognizable guards/E-stop/LOTO hardware, PBR-lite materials, ISO 3864/7010 safety colors, crisp EEVEE Next lighting)  
**Budget Profile:** Zero external funding / solo founder / local workstation GPU (no cloud GPU)  
**Worked Example:** 100-Ton H-Frame Hydraulic Press — Pinch-Point & Lockout/Tagout (LOTO) Failure in English, Hindi, and Marathi  

---

## 1. End-to-End Architecture

```mermaid
flowchart LR
    A["1. Shop-Floor Photos\n(8-10 angles + tape dims)"] --> B["2. Gemini API\n(Structured JSON Spec\nPAID Tier for Client IP)"]
    B --> C["3. Human Spec Check\n(Verify ratings, valves,\nunknown_measurements)"]
    C --> D["4. Blender 4.5 LTS\n(Modular bpy Assembly\n+ EEVEE Next GPU)"]
    D --> E["5. Rendered Frames\n(PNG seq / Key Stills\n+ .blend archive)"]
    C --> F["6. EN / HI / MR Script\n& SRT Subtitles\n(Commercial TTS / OSS)"]
    E --> G["7. FFmpeg 9.1 Assembly\n(H.264 MP4 + AAC\n+ UTF-8 SRT mov_text)"]
    F --> G
    G --> H["8. Mandatory EHS\n& Native Language\nQA Sign-Off"]
```

### Stage-by-Stage Responsibilities

1. **Shop-Floor Photo Capture (Client or Pune MIDC Site Visit)**  
   Capture **8–10 structured photos** with a tape measure or known-height reference object (`workflow/prompts/gemini_vision_to_spec.md`):
   - Front operator elevation (full floor-to-crown framing)
   - Left & right 3/4 views (side guards, pipes, disconnect cabinet)
   - **Rear view** (critical — hydraulic power packs, accumulators, and air valves usually hide behind presses)
   - Point-of-operation / die close-up (open ram clearance, light-curtain spacing)
   - Control pedestal / HMI close-up (E-stop collar, two-hand buttons, selector key)
   - Main electrical disconnect switch & LOTO hasp hole close-up
   - Hydraulic manifold, pressure gauge (bar/PSI dial), and isolation ball valve
   - Machine nameplate (voltage, kW, tonnage — blur serial/asset IDs if NDA requires)
   - Floor markings & surrounding clearance

2. **Gemini Multimodal Analysis -> Structured JSON Spec (`generate_spec_gemini.py`)**  
   Uses the official **`google-genai`** Python SDK (`from google import genai`) with `response_mime_type="application/json"` and low temperature (`0.1`) to populate `workflow/schema/machine_safety_spec.schema.json`.  
   Every component carries a mandatory `confidence` tag: `verified_photo`, `measured_site`, or `inferred_requires_check`. Unreadable nameplate values or obscured rear valves must be flagged in `machine.unverified_measurements` rather than guessed.

3. **Modular `bpy` Semi-Realistic Assembly (`build_press_scene_bpy.py`)**  
   Generates clean, chamfered (`BEVEL` modifier + `WEIGHTED_NORMAL`) CAD-like industrial assets in Blender 4.5.1 LTS rather than raw cubes or fragile AI-generated meshes. Benefits:
   - Exact parametric dimensions (meters, right-handed Z-up)
   - Clean animation rigs (moving upper ram, closing pinch zone, rotating rotary disconnect, needle sweep from 210 bar -> 0 bar, yellow mechanical die safety block moving into the die opening)
   - Reusable kitbash library (light curtains, E-stop pedestals, stack lights, LOTO hasps/padlocks, DANGER tags, ball valves, pressure gauges, ISO 3864 hazard floor borders)

4. **EEVEE Next GPU Rendering (Blender 4.5 LTS)**  
   Uses `BLENDER_EEVEE_NEXT` with **AgX** color management (`AgX - Medium High Contrast`) and calibrated 3-point + rim area lighting against a dark slate studio backdrop. On Blender 4.5 LTS, the **Vulkan graphics backend** (opt-in under *Preferences → System → Graphics Backend*) brings multithreaded shader compilation and smoother viewport performance alongside refined EEVEE Next shadow terminator bias controls.

5. **EN / HI / MR Narration & Subtitles (`generate_tts_and_subs.py`)**  
   Produces UTF-8 `.srt` files (`subs_en.srt`, `subs_hi.srt`, `subs_mr.srt`) with time-aligned cues for English (`en-IN`), Hindi (`hi-IN`), and Marathi (`mr-IN`), plus audio synthesis (offline silent WAV stub included for pipeline testing).

6. **FFmpeg 9.1 Assembly (`assemble_video_ffmpeg.py`)**  
   Muxes PNG frame sequences or key stills with AAC narration and UTF-8 `mov_text` soft subtitles (`eng`, `hin`, `mar`) into web/WhatsApp/LMS-ready H.264 MP4 (`yuv420p`, CRF 20).  
   *Devanagari note*: Soft `mov_text` tracks preserve UTF-8 Marathi/Hindi ligatures reliably across modern players. If burned-in subtitles are requested, use a Devanagari-capable font (e.g., `Nirmala UI` or `Noto Sans Devanagari`) via libass/FFmpeg `subtitles=` filter and inspect matra/conjunct shaping frame-by-frame.

7. **Mandatory Human EHS & Language QA Sign-Off**  
   No video leaves the studio with `qa_signoff.status == "draft_ai_generated"`. Final release requires written confirmation from the client's certified EHS officer / maintenance engineer plus a native Marathi/Hindi shop-floor check.

---

## 2. Verified Visual Color & Safety Standard (ISO 3864-1 / ISO 7010)

Standardizing color + geometric shape lets shop-floor workers comprehend hazards instantly across Marathi, Hindi, and English literacy levels:

| Color | ISO 3864-1 Geometric Shape | Meaning | Usage in Our Press Scene |
| :--- | :--- | :--- | :--- |
| **Red** (`#D92B2B`) | Circle with diagonal slash / Square (fire) | Prohibition / Stop / Emergency | Mushroom E-stop cap, LOTO personal padlock, DANGER tag header, pinch-zone overlay |
| **Yellow** (`#F4B400`) | Equilateral triangle (rounded corners) | Warning / Caution / Potential Hazard | Light-curtain stanchions, floor diagonal hazard perimeter, mechanical die safety block, warning triangle callout |
| **Blue** (`#0B66C3`) | Solid circle | Mandatory Action (e.g., PPE) | Mandatory safety glasses/footwear/LOTO callout markers |
| **Green** (`#159947`) | Square / Rectangle | Safe Condition / Go | Two-hand start buttons, 0-bar safe gauge mark, verified-isolation indicator |

*Worked Example Reference*: The hydraulic press LOTO sequence maps cleanly to the standard **6-step energy control procedure** documented in **OSHA 29 CFR 1910.147** (Prepare & Notify → Normal Shutdown → Energy Isolation → Apply LOTO Devices → Release Stored/Residual Energy & Block Ram → Verify Isolation / Try-Out), used as an internationally recognized technical framework alongside Indian statutory obligations (see `pune_midc_and_regulation.md`).

---

## 3. Verified API Pricing, Free Tiers & Privacy Rules (Late December 2026)

> **FX Assumption:** All USD → INR conversions below use **`₹93.00 / USD`** (late-December 2026 spot range reported at `₹92.85–₹93.20`, December 2026 average `₹92.55–₹93.06`).

### 3.1 Gemini API Pricing & Privacy (`ai.google.dev`)

| Model Tier | Input ($ / 1M tokens) | Output ($ / 1M tokens, incl. thinking) | Notes / Status (Late 2026) |
| :--- | ---: | ---: | :--- |
| **Gemini 2.5 Flash** (`gemini-2.5-flash`) | `$0.30` (cached `$0.03`) | `$2.50` | Cost-efficient legacy baseline; check deprecation routing before locking production IDs. |
| **Gemini 2.5 Pro** (`gemini-2.5-pro`) | `$1.25` (≤200K) / `$2.50` (>200K) | `$10.00` (≤200K) / `$15.00` (>200K) | Note: Google documentation notes deprecation/routing to newer Flash equivalents; verify current model list on `ai.google.dev`. |
| **Newer Flash Tier** (e.g., Gemini 3.6/3.8 Flash) | `$0.75` intro (`$1.50` std from Jan 1, 2027) | `$3.75` intro (`$7.50` std from Jan 1, 2027) | Intro window ends **Dec 31, 2026**; budget **standard rate** for 2027 operations! |
| **Gemini 2.5 Flash TTS** (preview/Vertex) | `$0.50` text input | `$10.00` audio output | Alternative native audio option alongside Cloud TTS. |

*Batch API & Caching*: Google offers **~50% discount** for asynchronous Batch API jobs and steep discounts (up to ~90%+) on cached prompt prefixes.

> **CRITICAL DATA PRIVACY CAVEAT (`ai.google.dev/gemini-api/terms`):**  
> - **Unpaid / Free Tier (India):** Prompts, images, and responses **MAY be used to improve Google products and reviewed by human annotators**. **NEVER** upload confidential client factory photos, proprietary tooling, serial-tagged nameplates, or worker faces on a free API key. *(Note: EEA/Switzerland/UK receive paid-tier privacy protections even on free quotas, but India is NOT covered by that exemption.)*  
> - **Paid Tier (Cloud Billing enabled):** Submitted data is **NOT used to train or improve Google models**. Always enable Cloud Billing before touching real client assets.

### 3.2 Text-to-Speech (TTS) Comparison for Marathi (`mr-IN`), Hindi (`hi-IN`) & English (`en-IN`)

| Provider / Tool | Free Tier / Credits | Paid Pricing (After Free Tier) | Marathi & Hindi Support | Commercial Rights / Licensing |
| :--- | :--- | :--- | :--- | :--- |
| **Google Cloud TTS — WaveNet** | **4M chars/month** free | `$4.00` / 1M chars | Yes (`mr-IN`, `hi-IN`, `en-IN`) | **Yes** (Commercial GCP ToS; billing enabled) |
| **Google Cloud TTS — Neural2** | **1M chars/month** free | `$16.00` / 1M chars | Expanding by locale — verify live voice list | **Yes** |
| **Google Cloud TTS — Chirp HD** | **1M chars/month** free | `$30.00` / 1M chars | Expanding by locale — verify live voice list | **Yes** |
| **Azure AI Speech — Neural** | **500K chars/month** free (F0) | `$15.00` / 1M chars (HD `~$22`) | Yes (`mr-IN`, `hi-IN`, `en-IN`) | **Yes** (Commercial Azure ToS) |
| **Sarvam AI — Bulbul TTS** | `₹100` starter credit | **₹2.00 / 1K chars** (V4 Flash); **₹3.00 / 1K** (V3) | **Excellent native Indic + code-switching** | **Yes** (Proprietary paid API; INR billing) |
| **ElevenLabs** | 10K chars/mo (**Non-commercial!**) | Starter `$6/mo` (30K chars); Creator `$22/mo` (121K chars) | Yes (Multilingual models; UPI supported) | **Paid tiers only** (Starter+) |
| **Indic Parler-TTS** (`ai4bharat`) | Unlimited local GPU | `₹0` API cost | Yes (20+ Indic languages incl. Marathi & Hindi) | **Apache 2.0** (Permissive commercial use; accept HF terms) |
| **Piper TTS** (`OHF-Voice/piper1-gpl`) | Unlimited local CPU | `₹0` API cost | Limited community Indic voices vs Sarvam/Parler | Engine GPL-3.0; **check individual voice training corpus license** |
| **`edge-tts`** (`rany2/edge-tts`) | Unofficial Edge endpoint | `₹0` | Yes (`mr-IN-AarohiNeural`, `hi-IN-SwaraNeural`) | **NO commercial rights** — wrapper is GPL-3.0, underlying Edge audio belongs to Microsoft. **Prototyping ONLY.** |

**Recommended Zero-Funding Production Strategy:**  
1. Prototype scripts & timing offline with `--provider stub` or `edge-tts` (strictly internal mockups, never shipped to clients!).  
2. For **first paid commercial videos**, use **Google Cloud TTS WaveNet** (inside 4M chars/mo free tier = ₹0 marginal cost with full commercial rights!) **OR** **Sarvam AI Bulbul V4 Flash** (~₹10 per 3-language 90-sec video!) when natural Pune Marathi/Hinglish code-switching matters most. Keep **Indic Parler-TTS (Apache 2.0)** as local GPU backup.

---

## 4. Per-Video Variable API, TTS & Electricity Cost Math (90-Second, 3-Language Video)

**Assumptions:**
- Runtime: **90 seconds (1.5 min)**, localized in **EN + HI + MR** (3 tracks)
- Gemini budget: **40,000 input tokens** (10 photos + schema + prompt + 1 revision call) and **15,000 output tokens** (JSON + EN/HI/MR scripts + thinking tokens)
- TTS budget: **5,000 characters total** across 3 languages (~1,300 chars/lang + buffer)
- Local workstation power (Maharashtra MSEDCL LT-1(B) slab 301–500 units = `₹15.03 + ₹1.60` wheeling = `₹16.64/kWh` variable + **16% Electricity Duty** ≈ **`₹19.30/kWh`**, excluding monthly FAC variance)
- Workstation energy: **8 hrs modeling/prep @ 0.15 kW (1.20 kWh)** + **2 hrs EEVEE Next render @ 0.35 kW (0.70 kWh)** = **1.90 kWh**

| Cost Line Item | Lean Launch Stack | Conservative Buffered Stack (2027 std rates + 3× retries) | Exact Formula |
| :--- | ---: | ---: | :--- |
| **Gemini API** | `₹4.60` (`$0.0495`) | `₹48.13` (`$0.5175`) | Lean: `(0.04×$0.30 + 0.015×$2.50)×93` • Buffered: `3×(0.04×$1.50 + 0.015×$7.50)×93` |
| **TTS (EN+HI+MR, 5K chars)** | `₹0.00` (GCP WaveNet free tier) | `₹10.00` (Sarvam Bulbul V4 Flash) | `5 × ₹2.00/1K chars` (or `0.005×$4×93 = ₹1.86` after 4M GCP free tier) |
| **Blender 4.5 + FFmpeg 9.1** | `₹0.00` | `₹0.00` | Free & open source (local PC) |
| **Local Electricity** | `₹36.67` | `₹63.69` | Lean: `1.90 kWh × ₹19.30` • Buffered (3× render = 3.30 kWh): `3.30 × ₹19.30` |
| **Pure Digital / API Total** | **`₹41.27`** | **`₹121.82`** | Remote-photo video cost floor (excl. labor) |

*Note*: Compare `₹41–₹122` in direct software/electricity cost against **India custom 3D industrial safety animation market benchmarks of `₹1,25,000–₹4,00,000+` per finished minute** (`arise3d.com`, `contentcabinet.in`). Our real bottleneck is **skilled human engineering/QA hours**, NOT compute or API fees.

---

## 5. Hardware & Render-Time Tuning (Local Workstation)

- **Engine:** `BLENDER_EEVEE_NEXT` (Blender 4.5.1 LTS). Enable **Vulkan** backend only after testing stability with your GPU driver.
- **Resolution & FPS:** `1280×720` @ `24 fps` for drafts & WhatsApp/mobile induction clips; `1920×1080` @ `24 fps` (or `1600×900` editorial) for final plant TV/LMS masters.
- **Sample Count:** `32` samples for animatic review, `64` samples for clean final frames (`taa_render_samples`).
- **Frame Budget (90s @ 24 fps = 2,160 frames):**
  - Instead of rendering every second of static narration at 24 fps, split shots into **short animated loops** (e.g., 96-frame press cycle, 72-frame valve close, 72-frame gauge drop) + **slow camera ken-burns/pan over high-res rendered stills** for explanation segments. This cuts render time by **60–75%** while looking *cleaner* and easier for operators to read.
- **Lighting & Materials:** Prefer crisp Principled BSDF materials (`Coat Weight`, `Metallic`, `Roughness`) + procedural `Noise` bump + `Bevel` + `WeightedNormal` modifiers over heavy 4K image textures. Keeps `.blend` files under ~5 MB and avoids VRAM bloat.

---

## 6. Failure Modes & Mandatory Safety Mitigations

| Failure Mode | Real-World Risk | Mitigation Built Into Pipeline |
| :--- | :--- | :--- |
| **AI hallucinates wrong guard/valve location** | Training operators to lock out the wrong switch or miss a rear hydraulic accumulator can cause fatal injury. | Mandatory rear photo capture; `confidence: "inferred_requires_check"` tag; `unverified_measurements` list; human comparison against OEM P&ID. |
| **Unsafe LOTO sequence (e.g., relying on E-Stop)** | E-Stop/light curtain stops control circuits only — stored pressure & gravity remain deadly. | Hard-coded prompt rule + `qa_signoff` gate ensuring electrical + hydraulic bleed + mechanical safety block + try-out steps are present. |
| **Awkward Marathi/Hindi machine translation** | Shop-floor workers ignore or misinterpret stiff literal Devanagari phrasing. | Prompt instructs natural Pune/Maharashtra industrial Marathi + English technical nouns (`E-Stop`, `LOTO`, `gauge`); mandatory native-speaker check. |
| **Devanagari subtitle shaping bugs in FFmpeg** | Broken matras/conjuncts make subtitles unreadable. | Default to UTF-8 `mov_text` soft muxing; test `Noto Sans Devanagari` / `Nirmala UI` manually if hard-burning subs. |
| **Confidential IP leaked via Free Gemini API** | Violation of client NDA / trade-secret exposure. | Code-level `--confirm-paid-or-public` block inside `generate_spec_gemini.py` before calling Gemini API. |
| **Unauthorized TTS commercial use** | Copyright/ToS dispute from shipping `edge-tts` audio to paying factories. | Explicit warning printed by `generate_tts_and_subs.py`; commercial production uses GCP WaveNet, Azure, Sarvam, ElevenLabs Paid, or Indic Parler-TTS. |

---

## 7. Mandatory EHS & Technical QA Sign-Off Checklist

Before delivering any MP4 to a plant floor:
- [ ] All energy sources match physical machine nameplate & OEM manual (Electrical V/phase, Hydraulic bar/PSI, Pneumatic bar, Accumulator pre-charge, Gravity/Ram mass).
- [ ] Rear/hidden valves and secondary power feeds verified on-site or via dated photo.
- [ ] No step implies E-Stop, light curtain, or PLC stop replaces physical Lockout/Tagout.
- [ ] Mechanical die safety blocks / pins explicitly shown when any hand enters die space.
- [ ] ISO 3864-1 colors and geometric shapes match plant signage rules.
- [ ] Marathi & Hindi narration reviewed aloud by a native shop-floor supervisor.
- [ ] Subtitle timing readable with ≥0.5 s breathing gap between cues; Devanagari glyphs verified visually.
- [ ] Client's certified EHS officer / maintenance head has signed written approval (`qa_signoff.status = "approved_for_render"` / `"released"`).
- [ ] Disclaimer card displayed at start/end stating video is an illustrative training aid supplementing site-specific SOPs.

---

## 8. Verified Execution Evidence (This Workstation)

Verified directly on **2026-12-26** using `workflow/`:
- Python 3.12.10 `py_compile`: passed on all 4 scripts (`generate_spec_gemini.py`, `build_press_scene_bpy.py`, `generate_tts_and_subs.py`, `assemble_video_ffmpeg.py`).
- Offline JSON Schema validation: `hydraulic_press_loto.json` passed against `machine_safety_spec.schema.json` (`components=8, hazards=2, loto_steps=6, languages=['en', 'hi', 'mr']`).
- Subtitle + stub WAV generation: `subs_en.srt`, `subs_hi.srt`, `subs_mr.srt` (6 cues each) + 90.0s offline WAV stubs generated.
- Blender 4.5.1 LTS (`BLENDER_EEVEE_NEXT`): rendered `assets/images/blender_press_render.png` (`1600×900`, 64 samples, **25.83 s** incl. initial shader compile, peak mem **86.18 MB**) and `assets/images/blender_press_loto_frame.png` (`1600×900`, 64 samples, **1.50 s** post-compile!) + saved `workflow/output/hydraulic_press_loto.blend`.
- FFmpeg 9.1 assembly: assembled real playable 90-sec Marathi-subtitled test MP4 (`workflow/output/videos/hydraulic_press_loto_mr.mp4` — verified via `ffprobe`: `h264` 1280×720 + `aac` + `mov_text` `mar` subtitles, `90.000000 s`, `1,520,929` bytes, encoded in `9.99 s` at `9×` realtime) using `assemble_video_ffmpeg.py --mode stills --lang mr --run`.

---

## 9. Source Registry (Accessed 2026-12-26)

| # | Title / Topic | Publisher | Exact URL | Reporting Year / Notes |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Gemini API Pricing (Token rates, Batch, Caching) | Google AI for Developers | https://ai.google.dev/gemini-api/docs/pricing | 2026 (intro Flash rates end Dec 31, 2026) |
| 2 | Gemini API Additional Terms of Service (Free vs Paid Data Privacy) | Google AI for Developers | https://ai.google.dev/gemini-api/terms | 2026 (EEA/CH/UK exception; India unpaid tier data used to improve products) |
| 3 | Google Cloud Text-to-Speech Pricing | Google Cloud | https://cloud.google.com/text-to-speech/pricing | 2026 (WaveNet 4M free / $4 per 1M) |
| 4 | Azure AI Speech Pricing | Microsoft Azure | https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/ | 2026 (F0 500K free; Neural ~$15/1M) |
| 5 | Sarvam AI Bulbul TTS Pricing & API Docs | Sarvam AI | https://www.sarvam.ai/api-pricing | 2026 (Bulbul V4 Flash ₹2/1K, V3 ₹3/1K) |
| 6 | ElevenLabs Pricing Plans & Commercial License | ElevenLabs | https://elevenlabs.io/pricing | 2026 (Paid Starter+ grants commercial rights; UPI supported) |
| 7 | `ai4bharat/indic-parler-tts` (Apache 2.0) | Hugging Face / AI4Bharat | https://huggingface.co/ai4bharat/indic-parler-tts | 2025/2026 (Apache 2.0; Hindi & Marathi) |
| 8 | `rany2/edge-tts` Repository & GPL-3.0 License | GitHub | https://github.com/rany2/edge-tts | 2026 (Unofficial Edge endpoint; non-commercial caveat) |
| 9 | `OHF-Voice/piper1-gpl` Repository & Licensing | GitHub / Open Home Foundation | https://github.com/OHF-Voice/piper1-gpl | 2026 (GPL-3.0 engine; check voice dataset lineage) |
| 10 | Blender 4.5 LTS Release Notes (EEVEE Next & Vulkan) | Blender Foundation | https://www.blender.org/download/releases/4-5/ | July 2025 LTS / 2026 |
| 11 | OSHA 29 CFR 1910.147 Control of Hazardous Energy (LOTO) | U.S. OSHA | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147 | Reference 6-step LOTO framework |
| 12 | ISO 3864-1 Safety Colours and Safety Signs | ISO / iTeh Standards | https://standards.iteh.ai/catalog/standards/iso/ | Shape + color standard reference |
| 13 | MSEDCL LT-I Residential Tariff (MERC Case No. 75 of 2025) | MSEDCL / Mahavitaran | https://www.mahadiscom.in/consumer/en/tariff-orders/ | FY 2025–26 & FY 2026–27 |
| 14 | India 3D Industrial Safety Animation Cost Benchmarks | Arise 3D / Content Cabinet | https://arise3d.com/ | 2025/2026 INR benchmark ₹1.25L–₹4.0L+/min |
| 15 | USD to INR Exchange Rate (Dec 2026 ~₹92.85–₹93.20) | Wise / ExchangeRates.org.uk | https://wise.com/us/currency-converter/usd-to-inr-rate | Dec 2026 spot reference (₹93/USD used) |
