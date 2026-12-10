from fastapi import APIRouter

from .routes import conjugations, languages, moods, tenses, verbs

api_router = APIRouter()

api_router.include_router(languages.router)
api_router.include_router(verbs.router)
api_router.include_router(tenses.router)
api_router.include_router(moods.router)
api_router.include_router(conjugations.router)
