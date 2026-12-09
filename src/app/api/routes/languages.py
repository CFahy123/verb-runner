from fastapi import APIRouter

from app.database import DbSession
from app.models import Language

router = APIRouter(prefix="")


# @router.post(
#     "/create",
#     response_model=BankAccountReadSchema,
#     status_code=status.HTTP_201_CREATED,
#     description=(
#         "Create a new bank account. Requires completed profile and at least one next of kin. Maximum 3 accounts per user"
#     ),
# )


@router.get("/languages")
def get_languages(db: DbSession):
    languages= db.query(Language).all()
    if languages is None:
        raise HTTPException(
            status_code=404,
            message="no language found"
        )
    return {"languages data"}