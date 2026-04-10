from sqlalchemy import String, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List


from models.base import Base

class Category(Base):
    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    questions: Mapped[List["Question"]] = relationship(
        back_populates="category"
    )

