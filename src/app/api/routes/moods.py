from fastapi import APIRouter, HTTPException, status

from app.database import DbSession
from app.models.lingustic import Language, Mood, Tense
from app.schemas.lingustic import MoodBase, MoodCreate, MoodResponse

router = APIRouter(
    prefix="/moods",
    tags=["Moods"]
)

@router.get(
    "/",
    response_model=list[MoodResponse],
    status_code=status.HTTP_200_OK
)
def get_moods(db:DbSession):
    return db.query(Mood).all()





