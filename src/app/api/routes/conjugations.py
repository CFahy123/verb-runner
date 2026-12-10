from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import joinedload

from app.database import DbSession
from app.models.lingustic import Conjugation, Tense
from app.schemas.conjugation import ConjugationResponse as ConjugationResponseAlt
from app.schemas.lingustic import (
    ConjugationBase,
    ConjugationResponse,
    ConjugationUpdate,
)

router = APIRouter(
    prefix="/conjugations",
    tags=["Conjugations"]
)


@router.get(
    "/",
    response_model=list[ConjugationResponse],
    status_code=status.HTTP_200_OK
)
def get_conjugations(
    verb_id: int,
    db: DbSession
):
    return db.query(Conjugation).filter(
        Conjugation.verb_id == verb_id
    ).all()

@router.get(
    "/alt",
    response_model=list[ConjugationResponseAlt],
    status_code=status.HTTP_200_OK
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
