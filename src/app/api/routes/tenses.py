from fastapi import APIRouter, HTTPException, status

from app.database import DbSession
from app.models.lingustic import Language, Mood, Tense
from app.schemas.lingustic import TenseCreate, TenseResponse, TenseUpdate

router = APIRouter(
    prefix="/tenses",
    tags=["Tenses"]
)


@router.get(
    "/",
    response_model=list[TenseResponse],
    status_code=status.HTTP_200_OK
)
def get_tenses(db: DbSession):
    return db.query(Tense).all()


@router.get(
    "/{tense_id}",
    response_model=TenseResponse,
    status_code=status.HTTP_200_OK
)
def get_tense(tense_id: int, db: DbSession):
    tense = db.query(Tense).filter(
        Tense.id == tense_id
    ).first()

    if tense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tense not found"
        )

    return tense



@router.post(
    "/",
    response_model=TenseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_tense(tense_data: TenseCreate, db: DbSession):

    language = db.query(Language).filter(
        Language.id == tense_data.language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    mood = db.query(Mood).filter(
        Mood.id == tense_data.mood_id
    ).first()

    if mood is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mood not found"
        )

    new_tense = Tense(
        language_id=tense_data.language_id,
        mood_id=tense_data.mood_id,
        name=tense_data.name,
        code=tense_data.code
    )

    db.add(new_tense)
    db.commit()
    db.refresh(new_tense)

    return new_tense


# UPDATE tense
@router.put(
    "/{tense_id}",
    response_model=TenseResponse,
    status_code=status.HTTP_200_OK
)
def update_tense(
    tense_id: int,
    tense_data: TenseUpdate,
    db: DbSession
):
    tense = db.query(Tense).filter(
        Tense.id == tense_id
    ).first()

    if tense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tense not found"
        )

    language = db.query(Language).filter(
        Language.id == tense_data.language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    mood = db.query(Mood).filter(
        Mood.id == tense_data.mood_id
    ).first()

    if mood is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mood not found"
        )

    tense.language_id = tense_data.language_id
    tense.mood_id = tense_data.mood_id
    tense.name = tense_data.name
    tense.code = tense_data.code

    db.commit()
    db.refresh(tense)

    return tense


# DELETE tense
@router.delete(
    "/{tense_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_tense(tense_id: int, db: DbSession):
    tense = db.query(Tense).filter(
        Tense.id == tense_id
    ).first()

    if tense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tense not found"
        )

    db.delete(tense)
    db.commit()