from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.models.lingustic import Language, Verb

VERBS = {
    "es": [
        {
            "infinitive": "hablar",
            "translation": "to speak",
            "conjugation_group": "ar",
            "is_reflexive": False,
        },
        {
            "infinitive": "comer",
            "translation": "to eat",
            "conjugation_group": "er",
            "is_reflexive": False,
        },
        {
            "infinitive": "vivir",
            "translation": "to live",
            "conjugation_group": "ir",
            "is_reflexive": False,
        },
        {
            "infinitive": "levantarse",
            "translation": "to get up",
            "conjugation_group": "ar",
            "is_reflexive": True,
        },
        {
            "infinitive": "ser",
            "translation": "to be",
            "conjugation_group": "irregular",
            "is_reflexive": False,
        },
    ],
}


def seed_verbs(db: Session):
    for language_code, verbs in VERBS.items():

        language = db.scalar(
            select(Language).where(
                Language.code == language_code
            )
        )

        if language is None:
            raise ValueError(
                f"Language {language_code} not found"
            )

        for data in verbs:
            existing = db.scalar(
                select(Verb).where(
                    Verb.language_id == language.id,
                    Verb.infinitive == data["infinitive"],
                )
            )

            if existing is None:
                db.add(
                    Verb(
                        language_id=language.id,
                        **data,
                    )
                )

    db.flush()