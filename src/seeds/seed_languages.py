from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.models.lingustic import Language

LANGUAGES = [
    {
        "code": "en",
        "name": "English",
        "is_active": False,
    },
    {
        "code": "es",
        "name": "Spanish",
        "is_active": True,
    },
    {
        "code": "de",
        "name": "German",
        "is_active": False,
    },
]


def seed_languages(db: Session):
    for data in LANGUAGES:
        language = db.scalar(
            select(Language).where(
                Language.code == data["code"]
            )
        )

        if language is None:
            db.add(Language(**data))

    db.flush()