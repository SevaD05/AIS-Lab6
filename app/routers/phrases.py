from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Phrase
from app.schemas import PhraseSchema

router = APIRouter(
    prefix="/phrases",
    tags=["Dictionary"]
)


@router.get("/", response_model=list[PhraseSchema])
def get_all_phrases(db: Session = Depends(get_db)):
    return db.query(Phrase).all()


@router.get("/search", response_model=list[PhraseSchema])
def search_phrases(
    q: str,
    db: Session = Depends(get_db)
):
    phrases = db.query(Phrase).filter(
        Phrase.phrase_en.ilike(f"%{q}%")
    ).all()

    return phrases

@router.get("/search/ru", response_model=list[PhraseSchema])
def search_phrases_ru(
    q: str,
    db: Session = Depends(get_db)
):
    phrases = db.query(Phrase).all()

    query = q.casefold()

    results = [
        phrase for phrase in phrases
        if query in (phrase.meaning_ru or "").casefold()
        or query in (phrase.analogue_ru or "").casefold()
    ]

    return results

@router.get("/{phrase_id}", response_model=PhraseSchema)
def get_phrase(phrase_id: int, db: Session = Depends(get_db)):
    phrase = db.query(Phrase).filter(
        Phrase.id == phrase_id
    ).first()

    if phrase is None:
        raise HTTPException(
            status_code=404,
            detail="Phrase not found"
        )

    return phrase