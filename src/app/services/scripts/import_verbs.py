import json

from app.database import SessionLocal
from app.schemas.ingestion.verb_import import VerbImport
from app.services.ingestion.verb_ingestion import ingest_verb


def import_verb_file(file_path: str):

    with open(file_path, encoding="utf-8") as file:
        raw_data = json.load(file)

    data = VerbImport.model_validate(raw_data)

    db = SessionLocal()

    try:
        result = ingest_verb(db, data)

        db.commit()

        print("Import successful!")
        print(f"Verb: {result.infinitive}")
        print(f"ID: {result.verb_id}")
        print(
            f"Conjugations: {result.conjugations_processed}"
        )

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()