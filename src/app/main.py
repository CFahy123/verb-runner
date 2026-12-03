from fastapi import FastAPI, HTTPException

from .database import DbSession
from .models import Language, Verb
from .schema import VerbCreate, VerbResponse

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/verbs")
def verbs(db: DbSession):
     return db.query(Verb).all() # type: ignore

@app.get("/verbs/{verb_id}")
def get_verb(verb_id: int, db: DbSession):
     verb = db.query(Verb).filter(Verb.id == verb_id).first()

     if verb is None:
        raise HTTPException(
            status_code=404,
            detail="Verb not found"
            )
     return verb


@app.post("/verbs", response_model=VerbResponse)
def create_verb(verb: VerbCreate, db: DbSession): # type: ignore
    new_verb = Verb(
        spanish=verb.spanish,
        english=verb.english
    )

    db.add(new_verb)
    db.commit()
    db.refresh(new_verb)

    return new_verb


@app.delete("/verbs/{verb_id}")
def delete(verb_id: int, db: DbSession):
     verb = db.query(Verb).filter(Verb.id == verb_id).first()

     if verb is None:
        raise HTTPException(
            status_code=404,
            detail="Verb not found"
        )

     db.delete(verb)
     db.commit()

     return {"message": f"Removed {verb_id}"}


@app.get("languages")
def get_languages(db: DbSession):
    languages= db.query(Language).all()
    if languages is None:
        raise HTTPException(
            status_code=404,
            message="no language found"
        )
    return {"languages data"}