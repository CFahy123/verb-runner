from sqlalchemy import (
    Boolean,
    ForeignKey,
    String,
    UniqueConstraint,
)
from sqlalchemy import (
    Enum as SAEnum,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from src.app.database import Base
from src.app.models.enums import (
    LinguisticPersonTypeEnum,
    LingusticMoodEnum,
    LingusticPersonNameEnum,
    LingusticTenseEnum,
)


class Language(Base):
    __tablename__ = "languages"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    verbs: Mapped[list[Verb]] = relationship(
        back_populates="language"
    )


class Verb(Base):
    __tablename__ = "verbs"

    __table_args__ = (
        UniqueConstraint(
            "language_id",
            "infinitive",
            name="uq_verb_language_infinitive",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id")
    )

    infinitive: Mapped[str] = mapped_column(String(100))
    translation: Mapped[str | None] = mapped_column(String(255))
    conjugation_group: Mapped[str | None] = mapped_column(String(20))
    is_reflexive: Mapped[bool] = mapped_column(Boolean, default=False)

    language: Mapped[Language] = relationship(
        back_populates="verbs"
    )

    conjugations: Mapped[list[Conjugation]] = relationship(
        back_populates="verb",
        cascade="all, delete-orphan",
    )


class Mood(Base):
    __tablename__ = "moods"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    code: Mapped[LingusticMoodEnum] = mapped_column(
        SAEnum(
        LingusticMoodEnum,
        values_callable=lambda enum: [e.value for e in enum]
    ),
    nullable=False,
    unique=True
    )


class Tense(Base):
    __tablename__ = "tenses"
    __table_args__ = (
    UniqueConstraint(
        "language_id",
        "mood_id",
        "code",
        name="uq_tense_language_mood_code",
    ),
)

    id: Mapped[int] = mapped_column(primary_key=True)
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id")
    )
    mood_id: Mapped[int] = mapped_column(
        ForeignKey("moods.id")
    )

    #name: Mapped[str] = mapped_column(String(100))
    name: Mapped[str] = mapped_column(String(50))
    code: Mapped[LingusticTenseEnum] = mapped_column(
        SAEnum(
        LingusticTenseEnum,
        values_callable=lambda enum: [e.value for e in enum]
    ),
    nullable=False
    )


    mood: Mapped[Mood] = relationship()
    conjugations: Mapped[list[Conjugation]] = relationship(
        back_populates="tense"
    )


class Person(Base):
    __tablename__ = "grammatical_persons"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20))
    code: Mapped[LingusticPersonNameEnum] = mapped_column(
        SAEnum(
        LingusticPersonNameEnum,
        values_callable=lambda enum: [e.value for e in enum]
    ),
    nullable=False
    )



class GrammaticalNumber(Base):
    __tablename__ = "grammatical_numbers"

    id: Mapped[int] = mapped_column(primary_key=True)
    #name: Mapped[str] = mapped_column(String(50))
    #name: LinguisticPersonTypeEnum
    name: Mapped[str] = mapped_column(String(20))
    code: Mapped[LinguisticPersonTypeEnum] = mapped_column(
        SAEnum(
        LinguisticPersonTypeEnum,
        values_callable=lambda enum: [e.value for e in enum]
    ),
    nullable=False
    )



class Conjugation(Base):
    __tablename__ = "conjugations"

    __table_args__ = (
        UniqueConstraint(
            "verb_id",
            "tense_id",
            "person_id",
            "number_id",
            name="uq_conjugation_combination",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    verb_id: Mapped[int] = mapped_column(
        ForeignKey("verbs.id")
    )
    tense_id: Mapped[int] = mapped_column(
        ForeignKey("tenses.id")
    )
    person_id: Mapped[int] = mapped_column(
        ForeignKey("grammatical_persons.id")
    )
    number_id: Mapped[int] = mapped_column(
        ForeignKey("grammatical_numbers.id")
    )

    conjugated_form: Mapped[str] = mapped_column(String(150))
    is_irregular: Mapped[bool] = mapped_column(Boolean, default=False)

    verb: Mapped[Verb] = relationship(
        back_populates="conjugations"
    )
    tense: Mapped[Tense] = relationship(
        back_populates="conjugations"
    )
    person: Mapped[Person] = relationship()
    grammatical_number: Mapped[GrammaticalNumber] = relationship()
