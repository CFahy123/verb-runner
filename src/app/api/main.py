from fastapi import APIRouter

from .routes import languages

api_router = APIRouter()

api_router.include_router(languages.router)
