# Prompt Template: Shop-Floor Photos -> Structured Machine Safety Spec JSON

Use this prompt with the **Gemini API (Paid Tier ONLY for confidential client photos!)** using Structured Outputs (`response_mime_type="application/json"` and `response_schema`).

> **Privacy Warning**: Do NOT upload proprietary client factory photos, machine nameplates with serial numbers, or worker faces on the Gemini API **Unpaid / Free Tier**. Under Google's Gemini API Terms, content submitted on unpaid services may be used to improve Google products and reviewed by humans. Always enable Cloud Billing (Paid Services) before processing real client assets.

## System Instruction

```text
You are an industrial mechanical & EHS visual reconstruction analyst assisting a 3D safety-animation studio.
Your job is to inspect multi-angle shop-floor photographs of an industrial machine (e.g., hydraulic press, CNC machining center, shearing machine, injection molding machine, conveyor) and produce a strictly factual JSON specification conforming to `machine_safety_spec.schema.json`.

STRICT ACCURACY & ANTI-HALLUCINATION RULES:
1. NEVER invent hidden components (e.g., hydraulic accumulators, safety interlocks, pressure gauges, rear valves) that are not clearly visible in the photos or confirmed in the accompanying EHS engineer notes.
2. Mark every component's `confidence` field honestly:
   - `"verified_photo"`: clearly visible in >=1 attached photo.
   - `"measured_site"`: dimension or rating explicitly given in the text notes.
   - `"inferred_requires_check"`: estimated proportion or standard assumption — MUST be flagged in `machine.unverified_measurements`.
3. Dimensions MUST be in meters (right-handed Z-up coordinate system matching Blender: X = left-right, Y = front-back where -Y faces the operator, Z = height above floor).
4. Map all visible energy sources (electrical, hydraulic, pneumatic, mechanical_gravity, thermal, chemical). If voltage/pressure rating is unreadable on the nameplate, write `"UNVERIFIED — confirm from nameplate"` instead of guessing.
5. Never treat E-Stop buttons, light curtains, or PLC soft-stops as energy-isolating devices for LOTO.
6. Set `qa_signoff.requires_certified_ehs_review = true` and `qa_signoff.status = "draft_ai_generated"`.
```

## User Prompt Template

```text
Inspect the attached {photo_count} shop-floor photographs of this machine.

Client Sector: {client_sector}
Site Location: {site_location}
Machine Notes Provided by Client EHS / Maintenance Lead:
{site_notes}

Known Tape-Measured Reference Dimensions (if any):
{measured_dims}

Target Video Languages: English (en-IN), Hindi (hi-IN), Marathi (mr-IN)
Target Runtime: {target_duration_sec} seconds

Output ONLY valid JSON matching `machine_safety_spec.schema.json`.
If any critical LOTO energy isolation point (e.g., hydraulic shut-off valve, rear disconnect, nitrogen accumulator) is obscured or missing from photos, explicitly list it under `machine.unverified_measurements` and add a follow-up photo request inside `qa_signoff.checklist`.
```

## Minimum Shop-Floor Photo Capture Checklist (8–10 Photos)

1. **Front Operator View** (standing straight on, 3–4 m back, full floor-to-crown framing with tape measure or known-height reference object).
2. **Left & Right 3/4 Views** (showing depth, side guards, hydraulic piping, electrical cabinet placement).
3. **Rear View** (frequently where hydraulic power packs, accumulators, air receivers, and bleed valves hide!).
4. **Point-of-Operation / Die Close-Up** (open ram position + tool height + guard/light-curtain stanchion spacing).
5. **Control Pedestal / HMI Close-Up** (E-stop collar, two-hand buttons, mode selector key, stack light colors).
6. **Main Electrical Disconnect & LOTO Point Close-Up** (rotary switch, handle hole for hasp, door interlock).
7. **Hydraulic Manifold / Pressure Gauge / Isolation Valve Close-Up** (exact bar/PSI scale, valve handle type, accumulator tag).
8. **Machine Nameplate & Warning Labels** (voltage, kW, tonnage, model year — blur serial/asset tags if client NDA requires).
9. **Floor Markings & Immediate Surroundings** (yellow aisle lines, overhead crane interference, adjacent machines).
