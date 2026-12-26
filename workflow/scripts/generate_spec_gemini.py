"""Generate or validate a machine safety video specification JSON using the Google GenAI SDK.

Supports zero-cost offline validation without an API key or third-party dependencies:
    python workflow/scripts/generate_spec_gemini.py --validate-only workflow/examples/hydraulic_press_loto.json

Live Gemini API mode (PAID tier recommended for confidential client factory photos):
    pip install google-genai pydantic
    $env:GEMINI_API_KEY = "your-key"
    python workflow/scripts/generate_spec_gemini.py --images img1.jpg img2.jpg --out output/spec.json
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

    # Use jsonschema if installed, otherwise fall back cleanly to built-in validator.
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

    # Extra semantic safety checks
    loto_steps = sorted(step["step_number"] for step in data.get("loto_sequence", []))
    if loto_steps != list(range(1, len(loto_steps) + 1)):
        print(f"[FAIL] LOTO steps are not contiguous starting at 1: {loto_steps}")
        return 1

    print(
        f"[OK] Validated {json_path.name} against {schema_path.name} using {engine} | "
        f"components={len(data['components'])}, hazards={len(data['hazards'])}, "
        f"loto_steps={len(loto_steps)}, languages={list(data['narration_tracks'].keys())}"
    )
    return 0


def generate_with_gemini(args: argparse.Namespace) -> int:
    if not args.i_confirm_paid_tier_or_non_confidential:
        print(
            "[SAFETY BLOCK] Gemini Free Tier may use submitted images/prompts for model improvement.\n"
            "Do NOT upload confidential client factory photos on an unpaid key.\n"
            "Re-run with --confirm-paid-or-public once billing is enabled (or photos are public/anonymized).",
            file=sys.stderr,
        )
        return 2

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY environment variable is not set.", file=sys.stderr)
        return 2

    try:
        from google import genai  # type: ignore
        from google.genai import types  # type: ignore
    except ImportError:
        print("[ERROR] Install the official SDK first: pip install google-genai", file=sys.stderr)
        return 2

    schema_text = args.schema.read_text(encoding="utf-8")
    prompt_text = args.prompt.read_text(encoding="utf-8")

    contents: list[Any] = [
        f"Follow these instructions strictly and return ONLY JSON conforming to this schema:\n{schema_text}\n\n{prompt_text}",
        f"Client Sector: {args.sector}\nSite Location: {args.site}\nNotes: {args.notes}\nTarget Duration: {args.duration}s",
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
    parser = argparse.ArgumentParser(description="Validate or generate machine safety video spec JSON.")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="Path to JSON Schema file.")
    parser.add_argument("--prompt", type=Path, default=DEFAULT_PROMPT, help="Path to vision prompt markdown.")
    parser.add_argument("--validate-only", type=Path, help="Validate an existing JSON spec offline and exit.")
    parser.add_argument("--dry-run", action="store_true", help="Print SDK request summary without calling API.")
    parser.add_argument("--images", type=Path, nargs="*", default=[], help="Input shop-floor photos.")
    parser.add_argument("--model", default="gemini-2.5-flash", help="Gemini model ID (override with newer Flash/Pro).")
    parser.add_argument("--sector", default="Automotive Stamping Tier-2")
    parser.add_argument("--site", default="Pune MIDC Belt")
    parser.add_argument("--notes", default="")
    parser.add_argument("--duration", type=int, default=90)
    parser.add_argument("--out", type=Path, default=Path("workflow/output/generated_spec.json"))
    parser.add_argument(
        "--confirm-paid-or-public",
        dest="i_confirm_paid_tier_or_non_confidential",
        action="store_true",
        help="Confirm either Paid API billing is active or photos are non-confidential.",
    )
    args = parser.parse_args()

    if args.validate_only:
        return validate_file(args.validate_only, args.schema)

    if args.dry_run:
        print(
            json.dumps(
                {
                    "mode": "dry-run",
                    "model": args.model,
                    "schema": str(args.schema),
                    "prompt": str(args.prompt),
                    "images": [str(p) for p in args.images],
                    "out": str(args.out),
                    "sdk": "google-genai (from google import genai)",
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
