
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import (
    LinguisticPersonTypeEnum,
    LingusticMoodEnum,
    LingusticPersonNameEnum,
    LingusticTenseEnum,
)


class ImportSchema(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class ConjugationFormImport(ImportSchema):
    form: str = Field(min_length=1, max_length=150)
    is_irregular: bool = False


ConjugationNumberMap = dict[
    LinguisticPersonTypeEnum,
    ConjugationFormImport,
]

ConjugationPersonMap = dict[
    LingusticPersonNameEnum,
    ConjugationNumberMap,
]

ConjugationTenseMap = dict[
    LingusticTenseEnum,
    ConjugationPersonMap,
]

ConjugationMoodMap = dict[
    LingusticMoodEnum,
    ConjugationTenseMap,
]


class VerbImport(ImportSchema):
    language: str = Field(min_length=2, max_length=10)
    infinitive: str = Field(min_length=1, max_length=100)

    translation: str | None = None
    conjugation_group: str | None = None
    is_reflexive: bool = False

    conjugations: dict[
        LingusticMoodEnum,
        dict[
            LingusticTenseEnum,
            dict[
                LingusticPersonNameEnum,
                dict[
                    LinguisticPersonTypeEnum,
                    ConjugationFormImport,
                ],
            ],
        ],
    ]
