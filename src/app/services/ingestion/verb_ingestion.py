# moods = {
#     mood.code: mood
#     for mood in db.scalars(select(Mood)).all()
# }

# persons = {
#     person.code: person
#     for person in db.scalars(select(Person)).all()
# }

# numbers = {
#     number.code: number
#     for number in db.scalars(select(GrammaticalNumber)).all()
# }


from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.models.lingustic import (
    Conjugation,
    GrammaticalNumber,
    Language,
    Mood,
    Person,
    Tense,
    Verb,
)
from app.schemas.ingestion.verb_import import VerbImport


@dataclass
class VerbIngestionResult:
    verb_id: int
    infinitive: str
    conjugations_processed: int


def ingest_verb(
    db: Session,
    data: VerbImport,
) -> VerbIngestionResult:
    """
    Create or update a verb and its conjugations.

    The caller is responsible for committing or rolling back
    the database transaction.
    """

    # --------------------------------------------------
    # 1. Resolve language
    # --------------------------------------------------

    language = db.scalar(
        select(Language).where(
            Language.code == data.language
        )
    )

    if language is None:
        raise ValueError(
            f"Language '{data.language}' not found"
        )

    # --------------------------------------------------
    # 2. Load reference data
    # --------------------------------------------------

    moods = {
        mood.code: mood
        for mood in db.scalars(
            select(Mood)
        ).all()
    }

    persons = {
        person.code: person
        for person in db.scalars(
            select(Person)
        ).all()
    }

    numbers = {
        number.code: number
        for number in db.scalars(
            select(GrammaticalNumber)
        ).all()
    }

    tenses = {
        (tense.mood_id, tense.code): tense
        for tense in db.scalars(
            select(Tense).where(
                Tense.language_id == language.id
            )
        ).all()
    }

    # --------------------------------------------------
    # 3. Validate references and prepare conjugations
    # --------------------------------------------------

    conjugation_rows = []

    for mood_code, tense_data in data.conjugations.items():

        mood = moods.get(mood_code)

        if mood is None:
            raise ValueError(
                f"Mood '{mood_code.value}' not found"
            )

        for tense_code, person_data in tense_data.items():

            tense = tenses.get(
                (mood.id, tense_code)
            )

            if tense is None:
                raise ValueError(
                    f"Tense '{tense_code.value}' not found "
                    f"for mood '{mood_code.value}' "
                    f"and language '{data.language}'"
                )

            for person_code, number_data in person_data.items():

                person = persons.get(person_code)

                if person is None:
                    raise ValueError(
                        f"Person '{person_code.value}' not found"
                    )

                for number_code, conjugation_data in number_data.items():

                    number = numbers.get(number_code)

                    if number is None:
                        raise ValueError(
                            f"Grammatical number "
                            f"'{number_code.value}' not found"
                        )

                    conjugation_rows.append(
                        {
                            "tense_id": tense.id,
                            "person_id": person.id,
                            "number_id": number.id,
                            "conjugated_form": conjugation_data.form,
                            "is_irregular": (
                                conjugation_data.is_irregular
                            ),
                        }
                    )

    # --------------------------------------------------
    # 4. Create or update verb
    # --------------------------------------------------

    verb_insert = insert(Verb).values(
        language_id=language.id,
        infinitive=data.infinitive,
        translation=data.translation,
        conjugation_group=data.conjugation_group,
        is_reflexive=data.is_reflexive,
    )

    verb_upsert = verb_insert.on_conflict_do_update(
        constraint="uq_verb_language_infinitive",
        set_={
            "translation": verb_insert.excluded.translation,
            "conjugation_group": (
                verb_insert.excluded.conjugation_group
            ),
            "is_reflexive": verb_insert.excluded.is_reflexive,
        },
    ).returning(Verb.id)

    verb_id = db.scalar(verb_upsert)

    if verb_id is None:
        raise RuntimeError(
            f"Could not create or update verb '{data.infinitive}'"
        )

    # --------------------------------------------------
    # 5. Insert or update conjugations
    # --------------------------------------------------

    if conjugation_rows:

        for row in conjugation_rows:
            row["verb_id"] = verb_id

        conjugation_insert = insert(
            Conjugation
        ).values(conjugation_rows)

        conjugation_upsert = (
            conjugation_insert.on_conflict_do_update(
                constraint="uq_conjugation_combination",
                set_={
                    "conjugated_form": (
                        conjugation_insert.excluded.conjugated_form
                    ),
                    "is_irregular": (
                        conjugation_insert.excluded.is_irregular
                    ),
                },
            )
        )

        db.execute(conjugation_upsert)

    # --------------------------------------------------
    # 6. Return import result
    # --------------------------------------------------

    return VerbIngestionResult(
        verb_id=verb_id,
        infinitive=data.infinitive,
        conjugations_processed=len(conjugation_rows),
    )

