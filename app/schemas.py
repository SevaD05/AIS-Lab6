from pydantic import BaseModel, ConfigDict


class PhraseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    phrase_en: str
    meaning_en: str | None = None
    meaning_ru: str | None = None
    analogue_ru: str | None = None
    example_en: str | None = None
    example_ru: str | None = None
    search_pattern: str | None = None