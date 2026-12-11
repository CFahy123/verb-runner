
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models import Conjugation, Tense, Verb


def get_verb_with_conjugations(
    db: Session,
    verb_id: int,
) -> Verb | None:

    stmt = (
        select(Verb)
        .where(Verb.id == verb_id)
        .options(
            selectinload(Verb.conjugations)
            .joinedload(Conjugation.tense)
            .joinedload(Tense.mood),

            selectinload(Verb.conjugations)
            .joinedload(Conjugation.person),

            selectinload(Verb.conjugations)
            .joinedload(Conjugation.grammatical_number),
        )
    )

    result = db.execute(stmt)

    return result.scalar_one_or_none()
