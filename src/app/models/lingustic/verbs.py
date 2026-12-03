from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Verb(Base):
    __tablename__ = "verbs"


    id: Mapped[int] = mapped_column(primary_key=True)
    english: Mapped[str] = mapped_column(String(100), nullable=False)
    spanish: Mapped[str] = mapped_column(String(100), nullable=False)



