from src.app.database import SessionLocal
from src.seeds.seed_tenses import seed_tenses


def main():
    with SessionLocal() as db:
        try:
            seed_tenses(db)
            db.commit()

            print("Tenses successfully seeded!")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    main()