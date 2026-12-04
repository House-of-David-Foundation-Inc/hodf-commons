import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker, SchemaError


def load_json_file(path: Path) -> object:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_validator(schema_path: Path) -> Draft202012Validator:
    schema = load_json_file(schema_path)
    if not isinstance(schema, dict):
        raise SchemaError(f"Schema at '{schema_path}' must be a JSON object.")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def select_schema_key(
    json_path: Path, payload: object, available_schemas: dict[str, Draft202012Validator]
) -> str:
    name = json_path.name.lower()
    if "music" in name and "music" in available_schemas:
        return "music"
    if "audio" in name and "audio" in available_schemas:
        return "audio"

    if isinstance(payload, dict):
        kind = str(
            payload.get("type") or payload.get("kind") or payload.get("category") or ""
        ).lower()
        if "music" in kind and "music" in available_schemas:
            return "music"
        if "audio" in kind and "audio" in available_schemas:
            return "audio"
        if (
            any(
                k in payload
                for k in ("bpm", "key", "tempo", "composer", "arrangement", "tracks")
            )
            and "music" in available_schemas
        ):
            return "music"

    if "audio" in available_schemas:
        return "audio"
    return next(iter(available_schemas.keys()))


def validate_metadata_tree(source_dir: Path, schemas_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []
    schema_files = {
        "audio": schemas_dir / "audio.schema.json",
        "music": schemas_dir / "music.schema.json",
    }

    validators: dict[str, Draft202012Validator] = {}
    for label, s_path in schema_files.items():
        if not s_path.exists():
            errors.append(f"Missing required schema file: '{s_path}'")
            continue
        try:
            validators[label] = build_validator(s_path)
        except (json.JSONDecodeError, SchemaError, OSError) as exc:
            errors.append(f"Invalid schema '{s_path}': {exc}")

    if len(validators) != len(schema_files):
        return False, errors

    if not source_dir.exists():
        return True, []

    json_files = sorted(
        p for p in source_dir.rglob("*") if p.is_file() and p.suffix.lower() == ".json"
    )

    for json_path in json_files:
        try:
            payload = load_json_file(json_path)
        except (json.JSONDecodeError, OSError) as exc:
            errors.append(f"{json_path}: JSON parse error -> {exc}")
            continue

        schema_key = select_schema_key(json_path, payload, validators)
        validator = validators[schema_key]
        validation_errors = sorted(
            validator.iter_errors(payload), key=lambda e: list(e.path)
        )

        for err in validation_errors:
            field_path = ".".join(str(part) for part in err.path) or "<root>"
            errors.append(
                f"{json_path} [{schema_key}.schema.json @ {field_path}]: {err.message}"
            )

    return len(errors) == 0, errors


def main() -> int:
    repo_root = Path(__file__).resolve().parents[2]
    source_dir = repo_root / "stories"
    schemas_dir = repo_root / "schemas"

    ok, errors = validate_metadata_tree(source_dir, schemas_dir)
    if not ok:
        print("Schema validation failed. Blocking R2 sync:", file=sys.stderr)
        for line in errors:
            print(f"  - {line}", file=sys.stderr)
        return 1

    print("JSON schema validation passed for all metadata files under 'stories/'.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
