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

# CONJUGATIONS = {
#     "hablar": {
#         "present": {
#             "first_person": {
#                 "singular": "hablo",
#                 "plural": "hablamos",
#             },
#             "second_person": {
#                 "singular": "hablas",
#                 "plural": "habláis",
#             },
#             "third_person": {
#                 "singular": "habla",
#                 "plural": "hablan",
#             },
#         },
#     },
# }

CONJUGATIONS = {
    "hablar": {
        "indicative": {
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
            "preterite": {
                "first_person": {
                    "singular": "hablé",
                    "plural": "hablamos",
                },
                "second_person": {
                    "singular": "hablaste",
                    "plural": "hablasteis",
                },
                "third_person": {
                    "singular": "habló",
                    "plural": "hablaron",
                },
            },
            "imperfect": {
                "first_person": {
                    "singular": "hablaba",
                    "plural": "hablábamos",
                },
                "second_person": {
                    "singular": "hablabas",
                    "plural": "hablabais",
                },
                "third_person": {
                    "singular": "hablaba",
                    "plural": "hablaban",
                },
            },
            "future": {
                "first_person": {
                    "singular": "hablaré",
                    "plural": "hablaremos",
                },
                "second_person": {
                    "singular": "hablarás",
                    "plural": "hablaréis",
                },
                "third_person": {
                    "singular": "hablará",
                    "plural": "hablarán",
                },
            },
            "conditional": {
                "first_person": {
                    "singular": "hablaría",
                    "plural": "hablaríamos",
                },
                "second_person": {
                    "singular": "hablarías",
                    "plural": "hablaríais",
                },
                "third_person": {
                    "singular": "hablaría",
                    "plural": "hablarían",
                },
            },
        },
        "subjunctive": {
            "present": {
                "first_person": {
                    "singular": "hable",
                    "plural": "hablemos",
                },
                "second_person": {
                    "singular": "hables",
                    "plural": "habléis",
                },
                "third_person": {
                    "singular": "hable",
                    "plural": "hablen",
                },
            },
            "imperfect": {
                "first_person": {
                    "singular": "hablara",
                    "plural": "habláramos",
                },
                "second_person": {
                    "singular": "hablaras",
                    "plural": "hablarais",
                },
                "third_person": {
                    "singular": "hablara",
                    "plural": "hablaran",
                },
            },
        },
    },
}




def seed_conjugations(db: Session):
    language = db.scalar(
        select(Language).where(Language.code == "es")
    )

    if language is None:
        raise ValueError("Spanish language not found")

    for verb_name, moods in CONJUGATIONS.items():

        verb = db.scalar(
            select(Verb).where(
                Verb.language_id == language.id,
                Verb.infinitive == verb_name,
            )
        )

        if verb is None:
            raise ValueError(f"Verb '{verb_name}' not found")

        for mood_code, tenses in moods.items():

            mood = db.scalar(
                select(Mood).where(
                    Mood.code == mood_code
                )
            )

            if mood is None:
                raise ValueError(f"Mood '{mood_code}' not found")

            for tense_code, persons in tenses.items():

                tense = db.scalar(
                    select(Tense).where(
                        Tense.language_id == language.id,
                        Tense.mood_id == mood.id,
                        Tense.code == tense_code,
                    )
                )

                if tense is None:
                    raise ValueError(
                        f"Tense '{tense_code}' not found "
                        f"for mood '{mood_code}'"
                    )

                for person_code, numbers in persons.items():

                    person = db.scalar(
                        select(Person).where(
                            Person.code == person_code
                        )
                    )

                    if person is None:
                        raise ValueError(
                            f"Person '{person_code}' not found"
                        )

                    for number_code, form in numbers.items():

                        number = db.scalar(
                            select(GrammaticalNumber).where(
                                GrammaticalNumber.code == number_code
                            )
                        )

                        if number is None:
                            raise ValueError(
                                f"Number '{number_code}' not found"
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
