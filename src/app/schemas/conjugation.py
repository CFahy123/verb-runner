from pydantic import AliasPath, BaseModel, Field

from app.schemas.lingustic import VerbResponse


class RelatedItem(BaseModel):
    name: str
    code: str

    model_config = {"from_attributes": True}


class TenseResponse(RelatedItem):
    mood: RelatedItem


class ConjugationResponse(BaseModel):
    id: int
    verb: str = Field(
        validation_alias=AliasPath("verb", "infinitive")
    )
    conjugated_form: str
    is_irregular: bool
    tense: TenseResponse
    person: RelatedItem
    grammatical_number: RelatedItem

    model_config = {"from_attributes": True}


####

class ConjugationFormResponse(BaseModel):
    form: str
    is_irregular: bool



class TenseTableResponse(BaseModel):
    name: str
    code: str
    conjugations: dict[str, ConjugationFormResponse]


class MoodTableResponse(BaseModel):
    name: str
    code: str
    tenses: list[TenseTableResponse]


class VerbTableResponse(BaseModel):
    verb: str
    moods: list[MoodTableResponse]


############

