from src.app.database import SessionLocal
from src.seeds.seed_conjugations import seed_conjugations
from src.seeds.seed_languages import seed_languages
from src.seeds.seed_reference_data import seed_reference_data
from src.seeds.seed_tenses import seed_tenses
from src.seeds.seed_verbs import seed_verbs


def seed_database():
    with SessionLocal() as db:
        try:
            seed_languages(db)
            seed_reference_data(db)
            seed_tenses(db)
            seed_verbs(db)
            seed_conjugations(db)

            db.commit()

            print("Database successfully seeded!")

        except Exception:
            db.rollback()
            raise



def seed_conjugations_only():
    with SessionLocal() as db:
        try:
            seed_conjugations(db)
            db.commit()
            print("Conjugations successfully seeded!")

        except Exception:
            db.rollback()
            raise

if __name__ == "__main__":
    seed_conjugations_only()