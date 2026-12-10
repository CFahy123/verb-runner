# from sqlalchemy import select
# from sqlalchemy.orm import joinedload, selectinload
# from src.app.models.linguistic import (
#     Conjugation,
#     Tense,
#     Verb,
# )


# def fetch_verb_conjugations(db: DbSession, verb_id: int):

#     statement = (
#         select(Verb)
#         .where(Verb.id == verb_id)
#         .options(
#             selectinload(Verb.conjugations)
#             .joinedload(Conjugation.tense)
#             .joinedload(Tense.mood),

#             selectinload(Verb.conjugations)
#             .joinedload(Conjugation.person),

#             selectinload(Verb.conjugations)
#             .joinedload(Conjugation.number),
#         )
#     )

#     return db.scalar(statement)