from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.models.enums import (
    LinguisticPersonTypeEnum,
    LingusticMoodEnum,
    LingusticPersonNameEnum,
)
from src.app.models.lingustic import GrammaticalNumber, Mood, Person

MOODS = [
    {"name": "Indicative", "code": LingusticMoodEnum.INDICATIVE},
    {"name": "Subjunctive", "code": LingusticMoodEnum.SUBJUNCTIVE},
    {"name": "Imperative", "code": LingusticMoodEnum.IMPERATIVE},
]

PERSONS = [
    {"name": "First Person", "code": LingusticPersonNameEnum.FIRST},
    {"name": "Second Person", "code": LingusticPersonNameEnum.SECOND},
    {"name": "Third Person", "code": LingusticPersonNameEnum.THIRD},
]

NUMBERS = [
    {"name": "Singular", "code": LinguisticPersonTypeEnum.SINGULAR},
    {"name": "Plural", "code": LinguisticPersonTypeEnum.PLURAL},
]


def insert_if_missing(db, model, records):
    for data in records:
        existing = db.scalar(
            select(model).where(
                model.code == data["code"]
            )
        )

        if existing is None:
            db.add(model(**data))

    db.flush()


def seed_reference_data(db: Session):
    insert_if_missing(db, Mood, MOODS)
    insert_if_missing(db, Person, PERSONS)
    insert_if_missing(db, GrammaticalNumber, NUMBERS)