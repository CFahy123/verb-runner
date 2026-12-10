from fastapi import APIRouter, HTTPException, status

from app.database import DbSession
from app.models.lingustic import Conjugation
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