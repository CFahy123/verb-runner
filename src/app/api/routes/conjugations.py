from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import joinedload

from app.api.queries.verb_conjugations import get_verb_with_conjugations
from app.api.utils.pronouns import PRONOUNS
from app.database import DbSession, get_db
from app.models.enums import LingusticTenseEnum
from app.models.lingustic import Conjugation, Tense, Verb
from app.schemas.conjugation import (
   ConjugationResponse as ConjugationResponseAlt,
)
from app.schemas.conjugation import (
   MoodTableResponse,
   TenseTableResponse,
   VerbTableResponse,
)
from app.schemas.lingustic import (
   ConjugationResponse,
)

router = APIRouter(
    prefix="/conjugations",
    tags=["Conjugations"]
)

# 1. Endpoint for individual conjugations
# GET /conjugations?verb=ir&tense=present
@router.get(
    "/",
    response_model=list[ConjugationResponse],
    status_code=status.HTTP_200_OK,
    description="""
    Endpoint for individual conjugations
    # When would you use this?
        -Looking up a particular conjugation.
        -Creating flashcards.
        -Creating quizzes.
        -Filtering conjugations by person, tense, or mood.
    """
)
def get_conjugations(
    verb: str,
    tense: LingusticTenseEnum,
    db: DbSession
):
   return (
        db.query(Conjugation)
        .join(Conjugation.verb)
        .join(Conjugation.tense)
        .filter(
            Verb.infinitive == verb,
            Tense.code == tense,
        )
        .all()
   )
@router.get(
    "/alt",
    response_model=list[ConjugationResponseAlt],
    status_code=status.HTTP_200_OK,
    description="""
    This endpoint returns the conjugations grouped by mood and tense.

    ## When would you use this?

    - Displaying a complete conjugation table.
    - Showing all moods and tenses for a verb.
    - Building a verb reference page.
    - Creating a language-learning interface.
    """
)
def get_conjugations_alt(
    verb_id: int,
    db: DbSession
):
    return (
        db.query(Conjugation)
        .options(
            joinedload(Conjugation.tense).joinedload(Tense.mood),
            joinedload(Conjugation.person),
            joinedload(Conjugation.grammatical_number),
        )
        .filter(Conjugation.verb_id == verb_id)
        .all()
    )

@router.get(
    "/verbs/{verb_id}/conjugation-table",
    response_model=VerbTableResponse,
)
def get_verb_conjugation_table(
    verb_id: int,
    db: Session = Depends(get_db),
):
    # 1. Fetch verb
    verb = get_verb_with_conjugations(db, verb_id)

    if verb is None:
        raise HTTPException(
            status_code=404,
            detail="Verb not found",
        )

    # 2. Group conjugations
    grouped = {}

    for conjugation in verb.conjugations:
        mood = conjugation.tense.mood
        tense = conjugation.tense

        person_code = conjugation.person.code.value
        number_code = conjugation.grammatical_number.code.value

        pronoun = PRONOUNS.get((person_code, number_code))

        if pronoun is None:
            continue

        if mood.id not in grouped:
            grouped[mood.id] = {
                "name": mood.name,
                "code": mood.code.value,
                "tenses": {},
            }

        if tense.id not in grouped[mood.id]["tenses"]:
            grouped[mood.id]["tenses"][tense.id] = {
                "name": tense.name,
                "code": tense.code.value,
                "conjugations": {},
            }

        grouped[mood.id]["tenses"][tense.id][
            "conjugations"
        ][pronoun] = {
            "form": conjugation.conjugated_form,
            "is_irregular": conjugation.is_irregular,
        }

    # 3. Build response
    moods = []

    for mood_data in grouped.values():
        tenses = [
            TenseTableResponse(
                name=tense_data["name"],
                code=tense_data["code"],
                conjugations=tense_data["conjugations"],
            )
            for tense_data in mood_data["tenses"].values()
        ]

        moods.append(
            MoodTableResponse(
                name=mood_data["name"],
                code=mood_data["code"],
                tenses=tenses,
            )
        )

    return VerbTableResponse(
        verb=verb.infinitive,
        moods=moods,
    )

