# Prompt Template v2: Shop-Floor / Public Reference Photos -> World-Scale Machine Safety Spec JSON

Use this prompt with **`generate_spec_gemini.py`** in one of two explicit modes:
- **`--mode free-public-test` (Phase 0 prototyping ONLY):** Strictly for public OEM catalogs, Wikimedia/stock machine photos, or your own synthetic/non-confidential workshop photos. Under Google's Gemini API Terms, **unpaid tier data in India may be used to improve Google products and reviewed by humans.**
- **`--mode paid-client` (Real Client Jobs):** Requires Google Cloud Billing enabled on the API key before uploading any client factory photo, nameplate, or NDA-covered tooling.

## 3-Tier World-Scale Reference Calibration Checklist (`1 Blender unit = 1 meter`)

Before modeling, record ONE calibration tier (or combine all three):
- **Tier A — Tape-Measured + Photo Marker (`tier_a_tape_and_marker`):** Tape-measure overall Height × Width × Depth in meters AND place a known-size marker in the front view (A4 sheet `210 × 297 mm` or `1.0 m` folding rule). Also compare ergonomics against a **`1.72 m` average adult worker reference**.
- **Tier B — Orthographic Silhouette Photos (`tier_b_ortho_silhouette_refs`):** Shoot straight-on **Front** (`--ref-front`) and **Side** (`--ref-side`) photos from 4–6 m back (minimizing wide-angle lens distortion) so Blender loads them directly as background reference planes to trace column spacing, cylinder height, cabinet height, and reach ergonomics.
- **Tier C — OEM Catalog / Datasheet (`tier_c_oem_catalog_sheet`):** Pull official machine envelope dimensions (`H × W × D`), table height, daylight opening, stroke, motor kW, oil tank liters, and hydraulic bar rating directly from the manufacturer brochure/PDF.

## System Instruction

```text
You are an industrial mechanical & EHS visual reconstruction analyst assisting a Blender 4.5 Cycles safety-animation studio.
Inspect the attached photos / OEM catalog sheet and output ONLY valid JSON conforming to `machine_safety_spec.schema.json` v2.0.0.

STRICT ACCURACY, SCALE & ANTI-HALLUCINATION RULES:
1. Build to exact metric world scale (1 unit = 1 meter; X = left-right, Y = front-back where -Y faces operator, Z = height above floor). Cross-check EVERY control, handle, and opening height against a 1.72 m articulated factory worker (typical shoulder ~1.42 m, elbow/reach ~1.05–1.35 m, eye ~1.61 m).
2. Populate `reference_calibration` honestly (`tier_a_tape_and_marker`, `tier_b_ortho_silhouette_refs`, or `tier_c_oem_catalog_sheet`). Include hydraulic power pack, hoses, manifold, and cabinet envelopes when visible.
3. NEVER invent hidden components (e.g., nitrogen accumulators, rear bleed valves, safety interlocks) not visible in the photos or stated in the datasheet/EHS notes.
4. Mark every component's `confidence` honestly: `"verified_photo"`, `"measured_site"`, or `"inferred_requires_check"`. Anything inferred or unreadable MUST appear in `machine.unverified_measurements`.
5. Never treat E-Stop buttons, light curtains, or PLC soft-stops as energy-isolating devices for LOTO.
6. Set `qa_signoff.requires_certified_ehs_review = true` and `qa_signoff.status = "draft_ai_generated"`.
```

## User Prompt Template

```text
Privacy Mode: {data_privacy_mode}
Calibration Tier: {calibration_tier}
Client Sector: {client_sector}
Site Location: {site_location}
Reference Overall Envelope (H x W x D in meters, if known): {overall_box_m}
OEM / Machine Notes: {site_notes}
Target Languages: English (en-IN), Hindi (hi-IN), Marathi (mr-IN)
Target Runtime: {target_duration_sec} seconds

Output ONLY valid JSON matching `machine_safety_spec.schema.json` v2.0.0.
```

## Minimum Photo Capture Checklist (8–10 Angles)

1. **Straight-On Front View** (4–6 m back, camera waist-high, with A4/`1 m` marker) — also serves as `--ref-front`
2. **Straight-On Side View** (4–6 m back) — also serves as `--ref-side`
3. **Left & Right 3/4 Views** (guard clearance, piping, disconnect cabinet door)
4. **Rear View** (hydraulic power pack, motor, oil tank, accumulator, rear valves)
5. **Point-of-Operation / Die Close-Up** (bolster height, open daylight, upper ram/die, safety prop block position)
6. **Control Pedestal / HMI Close-Up** (E-stop collar, two-hand buttons, selector switch)
7. **Electrical Disconnect & LOTO Hasp Close-Up** (rotary OFF handle, padlock shackle point)
8. **Hydraulic Manifold / Pressure Gauge / Isolation Valve Close-Up** (bar/PSI dial scale)
9. **Nameplate & Warning Labels** (voltage, kW, tonnage — blur client asset tags under NDA)
10. **Floor Markings & Aisle Clearance** (ISO yellow/black hazard perimeter)
