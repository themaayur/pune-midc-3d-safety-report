"""Generate or validate a machine safety video specification JSON v2.0 using the Google GenAI SDK.

Zero-cost offline validation (no API key required):
    python workflow/scripts/generate_spec_gemini.py --validate-only workflow/examples/hydraulic_press_loto.json

Mode A — Phase 0 Free Public/Synthetic Testing (NEVER upload confidential client photos!):
    $env:GEMINI_API_KEY = "YOUR_FREE_TIER_KEY"
    python workflow/scripts/generate_spec_gemini.py --mode free-public-test --images public_oem_press.jpg --out output/test_spec.json

Mode B — Paid Client Production (requires Cloud Billing enabled so Google does NOT train on client IP):
    $env:GEMINI_API_KEY = "YOUR_PAID_TIER_KEY"
    python workflow/scripts/generate_spec_gemini.py --mode paid-client --confirm-paid-billing --images site1.jpg site2.jpg --out output/client_spec.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

DEFAULT_SCHEMA = Path(__file__).resolve().parent.parent / "schema" / "machine_safety_spec.schema.json"
DEFAULT_PROMPT = Path(__file__).resolve().parent.parent / "prompts" / "gemini_vision_to_spec.md"


def _check_type(value: Any, expected_type: str) -> bool:
    if expected_type == "object":
        return isinstance(value, dict)
    if expected_type == "array":
        return isinstance(value, list)
    if expected_type == "string":
        return isinstance(value, str)
    if expected_type == "boolean":
        return isinstance(value, bool)
    if expected_type == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected_type == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return True


def _resolve_ref(ref: str, root_schema: dict[str, Any]) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise ValueError(f"Unsupported $ref: {ref}")
    node: Any = root_schema
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def validate_against_schema(
    data: Any,
    schema: dict[str, Any],
    root_schema: dict[str, Any] | None = None,
    path: str = "$",
) -> list[str]:
    """Minimal stdlib JSON Schema Draft-07 subset validator (no external pip deps required)."""
    if root_schema is None:
        root_schema = schema

    errors: list[str] = []
    if "$ref" in schema:
        schema = _resolve_ref(schema["$ref"], root_schema)

    if "const" in schema and data != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}, got {data!r}")

    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{path}: value {data!r} not in enum {schema['enum']!r}")

    expected_type = schema.get("type")
    if expected_type and not _check_type(data, expected_type):
        errors.append(f"{path}: expected type {expected_type}, got {type(data).__name__}")
        return errors

    if isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data:
                errors.append(f"{path}: missing required key '{req}'")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in data:
                if key not in props:
                    errors.append(f"{path}: unexpected additional property '{key}'")
        for key, subschema in props.items():
            if key in data:
                errors.extend(validate_against_schema(data[key], subschema, root_schema, f"{path}.{key}"))

    elif isinstance(data, list):
        if "minItems" in schema and len(data) < schema["minItems"]:
            errors.append(f"{path}: expected at least {schema['minItems']} items, got {len(data)}")
        if "maxItems" in schema and len(data) > schema["maxItems"]:
            errors.append(f"{path}: expected at most {schema['maxItems']} items, got {len(data)}")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for idx, item in enumerate(data):
                errors.extend(validate_against_schema(item, item_schema, root_schema, f"{path}[{idx}]"))

    elif isinstance(data, str):
        if "minLength" in schema and len(data) < schema["minLength"]:
            errors.append(f"{path}: string length {len(data)} < minLength {schema['minLength']}")

    elif isinstance(data, (int, float)) and not isinstance(data, bool):
        if "minimum" in schema and data < schema["minimum"]:
            errors.append(f"{path}: value {data} < minimum {schema['minimum']}")
        if "exclusiveMinimum" in schema and data <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: value {data} <= exclusiveMinimum {schema['exclusiveMinimum']}")
        if "maximum" in schema and data > schema["maximum"]:
            errors.append(f"{path}: value {data} > maximum {schema['maximum']}")

    return errors


def validate_file(json_path: Path, schema_path: Path) -> int:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    try:
        import jsonschema  # type: ignore

        jsonschema.validate(instance=data, schema=schema)
        engine = "jsonschema"
    except ImportError:
        errors = validate_against_schema(data, schema)
        if errors:
            print(f"[FAIL] {json_path} failed schema validation ({len(errors)} errors):")
            for err in errors:
                print(f"  - {err}")
            return 1
        engine = "stdlib-validator"

    loto_steps = sorted(step["step_number"] for step in data.get("loto_sequence", []))
    if loto_steps != list(range(1, len(loto_steps) + 1)):
        print(f"[FAIL] LOTO steps are not contiguous starting at 1: {loto_steps}")
        return 1

    cal = data.get("reference_calibration", {})
    print(
        f"[OK] Validated {json_path.name} against {schema_path.name} v{data['schema_version']} using {engine} | "
        f"engine={data['visual_style']['render_engine']}, worker_ref={cal.get('human_reference_m')}m, "
        f"tier={cal.get('calibration_tier')}, components={len(data['components'])}, "
        f"loto_steps={len(loto_steps)}, langs={list(data['narration_tracks'].keys())}"
    )
    return 0


def generate_with_gemini(args: argparse.Namespace) -> int:
    if args.mode == "paid-client" and not args.confirm_paid_billing:
        print(
            "[SAFETY BLOCK] --mode paid-client requires --confirm-paid-billing to confirm Google Cloud Billing "
            "is active so client photos/IP are NOT used to train Google models.",
            file=sys.stderr,
        )
        return 2

    if args.mode == "free-public-test":
        print(
            "[PHASE 0 FREE-TIER NOTICE] Using free_public_test_non_confidential mode.\n"
            "  - ONLY pass public OEM catalogs, Wikimedia/stock photos, or your own synthetic test photos.\n"
            "  - NEVER upload client factory photos, NDA dies, nameplates, or worker faces on a free key.\n"
            "  - Check live per-project RPM/TPM/RPD quotas at https://aistudio.google.com/rate-limit",
            file=sys.stderr,
        )

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY environment variable is not set.", file=sys.stderr)
        return 2

    try:
        from google import genai  # type: ignore
        from google.genai import types  # type: ignore
    except ImportError:
        print("[ERROR] Install the official SDK first: pip install google-genai pydantic", file=sys.stderr)
        return 2

    privacy_label = (
        "free_public_test_non_confidential" if args.mode == "free-public-test" else "paid_client_confidential"
    )
    schema_text = args.schema.read_text(encoding="utf-8")
    prompt_text = args.prompt.read_text(encoding="utf-8")

    contents: list[Any] = [
        f"Follow these instructions strictly and return ONLY JSON conforming to this schema:\n{schema_text}\n\n{prompt_text}",
        (
            f"data_privacy_mode: {privacy_label}\n"
            f"calibration_tier: {args.calibration_tier}\n"
            f"Client Sector: {args.sector}\nSite Location: {args.site}\n"
            f"Notes: {args.notes}\nTarget Duration: {args.duration}s"
        ),
    ]
    for img_path in args.images:
        mime = "image/png" if img_path.suffix.lower() == ".png" else "image/jpeg"
        contents.append(types.Part.from_bytes(data=img_path.read_bytes(), mime_type=mime))

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=args.model,
        contents=contents,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.1,
        ),
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(response.text, encoding="utf-8")
    print(f"[INFO] Wrote Gemini response to {args.out}. Running schema validation...")
    return validate_file(args.out, args.schema)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or generate v2.0 world-scale machine safety spec JSON.")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="Path to JSON Schema file.")
    parser.add_argument("--prompt", type=Path, default=DEFAULT_PROMPT, help="Path to vision prompt markdown.")
    parser.add_argument("--validate-only", type=Path, help="Validate an existing JSON spec offline and exit.")
    parser.add_argument("--dry-run", action="store_true", help="Print SDK request summary without calling API.")
    parser.add_argument(
        "--mode",
        choices=["free-public-test", "paid-client"],
        default="free-public-test",
        help="free-public-test (public/synthetic data ONLY) or paid-client (Cloud Billing required).",
    )
    parser.add_argument(
        "--confirm-paid-billing",
        action="store_true",
        help="Required with --mode paid-client to confirm Cloud Billing is enabled.",
    )
    parser.add_argument(
        "--calibration-tier",
        choices=["tier_a_tape_and_marker", "tier_b_ortho_silhouette_refs", "tier_c_oem_catalog_sheet"],
        default="tier_a_tape_and_marker",
    )
    parser.add_argument("--images", type=Path, nargs="*", default=[], help="Input reference photos.")
    parser.add_argument("--model", default="gemini-2.5-flash", help="Gemini model ID.")
    parser.add_argument("--sector", default="Automotive Stamping Tier-2")
    parser.add_argument("--site", default="Pune MIDC Belt")
    parser.add_argument("--notes", default="")
    parser.add_argument("--duration", type=int, default=90)
    parser.add_argument("--out", type=Path, default=Path("workflow/output/generated_spec.json"))
    args = parser.parse_args()

    if args.validate_only:
        return validate_file(args.validate_only, args.schema)

    if args.dry_run:
        print(
            json.dumps(
                {
                    "mode": "dry-run",
                    "privacy_mode": args.mode,
                    "calibration_tier": args.calibration_tier,
                    "model": args.model,
                    "schema": str(args.schema),
                    "prompt": str(args.prompt),
                    "images": [str(p) for p in args.images],
                    "out": str(args.out),
                    "sdk": "google-genai (from google import genai)",
                    "rate_limits_console": "https://aistudio.google.com/rate-limit",
                },
                indent=2,
            )
        )
        return 0

    if not args.images:
        parser.error("Provide --validate-only <file.json>, --dry-run, or --images <img1> ...")
    return generate_with_gemini(args)


if __name__ == "__main__":
    raise SystemExit(main())
