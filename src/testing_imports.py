from app.database import SessionLocal
from app.services.ingestion.json_loader import import_verb_json


def main():
    db = SessionLocal()

    try:
        result = import_verb_json(
            db,
            "app/data/verbs/es/ir.json",
        )

        print("Import successful!")
        print(f"Verb: {result.infinitive}")
        print(f"ID: {result.verb_id}")
        print(
            f"Conjugations: {result.conjugations_processed}"
        )

    finally:
        db.close()


if __name__ == "__main__":
    main()