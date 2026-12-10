from fastapi import APIRouter, HTTPException, status

from app.database import DbSession
from app.models.lingustic import Language
from app.schemas.lingustic import LanguageCreate, LanguageResponse, LanguageUpdate

router = APIRouter(
    prefix="/languages",
    tags=["Languages"],
)



@router.get("/",
 response_model=list[LanguageResponse],
 status_code=status.HTTP_200_OK,
 description="Fetch the available languages"
 )
def get_languages(db: DbSession):
    languages= db.query(Language).all()
    # if not languages:
    #     raise HTTPException(
    #         status_code=404,
    #         message="no language found"
    #     )
    return languages



@router.post("",
    response_model = LanguageResponse,
    status_code= status.HTTP_201_CREATED,
    description = "Insert a new language",
)
def create_language(db: DbSession, language: LanguageCreate):
    new_language = Language(
        name=language.name,
        code=language.code,
    )

    db.add(new_language)
    db.commit()
    db.refresh(new_language)

    return new_language


@router.put(
    "/{language_id}",
    response_model=LanguageResponse,
    status_code=status.HTTP_200_OK,
    description="Update an existing language",
)
def update_language(
    language_id: int,
    language_data: LanguageUpdate,
    db: DbSession
):
    language = db.query(Language).filter(
        Language.id == language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    language.name = language_data.name
    language.code = language_data.code

    db.commit()
    db.refresh(language)

    return language

@router.delete(
    "/{language_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    description="Delete a language",
)
def delete_language(
    language_id: int,
    db: DbSession
):
    language = db.query(Language).filter(
        Language.id == language_id
    ).first()

    if language is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Language not found"
        )

    db.delete(language)
    db.commit()
