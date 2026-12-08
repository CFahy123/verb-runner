from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.models.enums import LingusticTenseEnum
from src.app.models.lingustic import Language, Mood, Tense

TENSES = {
    "es": [
        {
            "code": LingusticTenseEnum.PRESENT,
            "name": "Present",
            "mood": "indicative",
        },
        {
            "name": "Preterite",
            "code": LingusticTenseEnum.PRETERITE,
            "mood": "indicative",
        },
        {
            "name": "Imperfect",
            "code": LingusticTenseEnum.IMPERFECT,
            "mood": "indicative",
        },
        {
            "name": "Future",
            "code": LingusticTenseEnum.FUTURE,
            "mood": "indicative",
        },
        {
            "name": "Conditional",
            "code": LingusticTenseEnum.CONDITIONAL,
            "mood": "indicative",
        },
        {
            "name": "Present",
            "code": LingusticTenseEnum.PRESENT,
            "mood": "subjunctive",
        },
        {
            "name": "Imperfect",
            "code": LingusticTenseEnum.IMPERFECT,
            "mood": "subjunctive",
        },
    ],
}


def seed_tenses(db: Session):
    for language_code, tenses in TENSES.items():

        language = db.scalar(
            select(Language).where(
                Language.code == language_code
            )
        )

        if language is None:
            raise ValueError(
                f"Language {language_code} not found"
            )

        for data in tenses:
            mood = db.scalar(
                select(Mood).where(
                    Mood.code == data["mood"]
                )
            )

            if mood is None:
                raise ValueError(
                    f"Mood {data['mood']} not found"
                )

            existing = db.scalar(
                select(Tense).where(
                    Tense.language_id == language.id,
                    Tense.mood_id == mood.id,
                    Tense.code == data["code"],
                )
            )

            if existing is None:
                db.add(
                    Tense(
                        language_id=language.id,
                        mood_id=mood.id,
                        name=data["name"],
                        code=data["code"],
                    )
                )

    db.flush()