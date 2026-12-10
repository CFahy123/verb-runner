from pydantic import BaseModel


class RelatedItem(BaseModel):
    name: str
    code: str

    model_config = {"from_attributes": True}


class TenseResponse(RelatedItem):
    mood: RelatedItem


class ConjugationResponse(BaseModel):
    id: int
    conjugated_form: str
    is_irregular: bool
    tense: TenseResponse
    person: RelatedItem
    grammatical_number: RelatedItem

    model_config = {"from_attributes": True}