from pydantic import BaseModel, Field


class VerbCreate(BaseModel):
    spanish: str = Field(max_length=40)
    english: str = Field(max_length=40)

class VerbResponse(BaseModel):
    id: int