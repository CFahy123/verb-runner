from pydantic import BaseModel

from app.models.enums import LingusticMoodEnum, LingusticTenseEnum


class LanguageCreate(BaseModel):
    name: str
    code: str

class LanguageUpdate(BaseModel):
    name: str
    code: str

class LanguageResponse(BaseModel):
    id: int
    name: str
    code: str

    model_config = {"from_attributes": True}

# verbs


class VerbCreate(BaseModel):
    language_id: int
    infinitive: str
    translation: str | None = None
    conjugation_group: str | None = None
    is_reflexive: bool = False


class VerbUpdate(BaseModel):
    language_id: int
    infinitive: str
    translation: str | None = None
    conjugation_group: str | None = None
    is_reflexive: bool


class VerbResponse(BaseModel):
    id: int
    language_id: int
    infinitive: str
    translation: str | None
    conjugation_group: str | None
    is_reflexive: bool

    model_config = {"from_attributes": True}


# tense

class TenseCreate(BaseModel):
    language_id: int
    mood_id: int
    name: str
    code: LingusticTenseEnum


class TenseUpdate(BaseModel):
    language_id: int
    mood_id: int
    name: str
    code: LingusticTenseEnum


class TenseResponse(BaseModel):
    id: int
    language_id: int
    mood_id: int
    name: str
    code: LingusticTenseEnum

    model_config = {"from_attributes": True}


# mood

class MoodBase(BaseModel):
    name: str
    code: LingusticMoodEnum


class MoodCreate(MoodBase):
    pass


class MoodResponse(MoodBase):
    id: int
    name: str
    code: LingusticMoodEnum

    model_config = {"from_attributes": True}


# conjugations

class ConjugationBase(BaseModel):
    conjugated_form: str
    is_irregular: bool

class ConjugationResponse(ConjugationBase):
    id: int
    verb_id: int
    tense_id: int
    person_id: int
    number_id: int

    model_config = {"from_attributes": True}


# class ConjugationUpdate(BaseModel):
#     conjugated_form: str | None = None
#     is_irregular: bool | None = None