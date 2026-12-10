
import json
from pathlib import Path

from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.schemas.ingestion.verb_import import VerbImport
from app.services.ingestion.verb_ingestion import (
    VerbIngestionResult,
    ingest_verb,
)


def load_verb_json(file_path: str | Path) -> VerbImport:
    """
    Load and validate a verb JSON file.

    Returns a validated VerbImport instance.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Verb JSON file not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Path is not a file: {path}"
        )

    if path.suffix.lower() != ".json":
        raise ValueError(
            f"Expected a JSON file, received: {path.suffix}"
        )

    try:
        with path.open("r", encoding="utf-8") as file:
            raw_data = json.load(file)

    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON in file '{path}': {exc}"
        ) from exc

    try:
        return VerbImport.model_validate(raw_data)

    except ValidationError as exc:
        raise ValueError(
            f"Invalid verb data in '{path}':\n{exc}"
        ) from exc


def import_verb_json(
    db: Session,
    file_path: str | Path,
) -> VerbIngestionResult:
    """
    Load, validate and import a verb JSON file.

    The entire operation is committed on success
    and rolled back on failure.
    """

    try:
        verb_data = load_verb_json(file_path)

        result = ingest_verb(
            db=db,
            data=verb_data,
        )

        db.commit()

        return result

    except Exception:
        db.rollback()
        raise
