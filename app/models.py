from sqlalchemy import Column, Integer, Text

from app.database import Base


class Phrase(Base):
    __tablename__ = "phrases"

    id = Column(Integer, primary_key=True, index=True)
    phrase_en = Column(Text, nullable=False)
    meaning_en = Column(Text)
    meaning_ru = Column(Text)
    analogue_ru = Column(Text)
    example_en = Column(Text)
    example_ru = Column(Text)
    search_pattern = Column(Text)