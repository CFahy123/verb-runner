from fastapi import APIRouter, HTTPException, status

from app.database import DbSession
from app.models.lingustic import Language, Verb
from app.schemas.lingustic import VerbCreate, VerbResponse, VerbUpdate

router = APIRouter(
    prefix="/verbs",
    tags=["Verbs"]
)



@router.get(
    "/",
    response_model=list[VerbResponse],
    status_code=status.HTTP_200_OK
)
def get_verbs(db: DbSession):
    return db.query(Verb).all()


# GET one verb
@router.get(
    "/{verb_id}",
    response_model=VerbResponse,
    status_code=status.HTTP_200_OK
)
def get_verb(verb_id: int, db: DbSession):
    verb = db.query(Verb).filter(
        Verb.id == verb_id
    ).first()

    if verb is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Verb not found"
        )

    return verb


# CREATE verb
@router.post(
    "/",
    response_model=VerbResponse,
    status_code=status.HTTP_201_CREATED
)
def create_verb(verb_data: VerbCreate, db: DbSession):

    language = db.query(Language).filter(
        Language.id == verb_data.language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    new_verb = Verb(
        language_id=verb_data.language_id,
        infinitive=verb_data.infinitive,
        translation=verb_data.translation,
        conjugation_group=verb_data.conjugation_group,
        is_reflexive=verb_data.is_reflexive
    )

    db.add(new_verb)
    db.commit()
    db.refresh(new_verb)

    return new_verb


# UPDATE verb
@router.put(
    "/{verb_id}",
    response_model=VerbResponse,
    status_code=status.HTTP_200_OK
)
def update_verb(
    verb_id: int,
    verb_data: VerbUpdate,
    db: DbSession
):
    verb = db.query(Verb).filter(
        Verb.id == verb_id
    ).first()

    if verb is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Verb not found"
        )

    language = db.query(Language).filter(
        Language.id == verb_data.language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    verb.language_id = verb_data.language_id
    verb.infinitive = verb_data.infinitive
    verb.translation = verb_data.translation
    verb.conjugation_group = verb_data.conjugation_group
    verb.is_reflexive = verb_data.is_reflexive

    db.commit()
    db.refresh(verb)

    return verb


# DELETE verb
@router.delete(
    "/{verb_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_verb(verb_id: int, db: DbSession):
    verb = db.query(Verb).filter(
        Verb.id == verb_id
    ).first()

    if verb is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Verb not found"
        )

    db.delete(verb)
    db.commit()