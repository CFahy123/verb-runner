from sqlalchemy import select
from sqlalchemy.orm import Session

from src.app.models.lingustic import (
    Conjugation,
    GrammaticalNumber,
    Language,
    Mood,
    Person,
    Tense,
    Verb,
)

CONJUGATIONS = {
    "hablar": {
        "present": {
            "first_person": {
                "singular": "hablo",
                "plural": "hablamos",
            },
            "second_person": {
                "singular": "hablas",
                "plural": "habláis",
            },
            "third_person": {
                "singular": "habla",
                "plural": "hablan",
            },
        },
    },
}


def seed_conjugations(db: Session):
    language = db.scalar(
        select(Language).where(Language.code == "es")
    )

    mood = db.scalar(
        select(Mood).where(Mood.code == "indicative")
    )

    for verb_name, tenses in CONJUGATIONS.items():

        verb = db.scalar(
            select(Verb).where(
                Verb.language_id == language.id,
                Verb.infinitive == verb_name,
            )
        )

        for tense_code, persons in tenses.items():

            tense = db.scalar(
                select(Tense).where(
                    Tense.language_id == language.id,
                    Tense.mood_id == mood.id,
                    Tense.code == tense_code,
                )
            )

            for person_code, numbers in persons.items():

                person = db.scalar(
                    select(Person).where(
                        Person.code == person_code
                    )
                )

                for number_code, form in numbers.items():

                    number = db.scalar(
                        select(GrammaticalNumber).where(
                            GrammaticalNumber.code == number_code
                        )
                    )

                    existing = db.scalar(
                        select(Conjugation).where(
                            Conjugation.verb_id == verb.id,
                            Conjugation.tense_id == tense.id,
                            Conjugation.person_id == person.id,
                            Conjugation.number_id == number.id,
                        )
                    )

                    if existing is None:
                        db.add(
                            Conjugation(
                                verb_id=verb.id,
                                tense_id=tense.id,
                                person_id=person.id,
                                number_id=number.id,
                                conjugated_form=form,
                                is_irregular=False,
                            )
                        )

    db.flush()