import csv
import asyncio
import itertools

from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.domain.models import Dictionary
from app.core.loggers import scripts_logger as logger
from app.infrastructure.db.session import async_session


async def load_dictionary_from_csv(file_path: str):
    async with async_session() as session:
        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')

            while True:
                batch = list(itertools.islice(reader, settings.batch_size))
                if not batch:
                    break

                dictionaries = []
                for row in batch:
                    try:
                        dictionaries.append(
                            Dictionary(
                                id=int(row["id"]),
                                name=row["name"],
                            )
                        )
                    except Exception as e:
                        logger.error(f"Error parsing row {row}: {e}")

                session.add_all(dictionaries)

                try:
                    await session.commit()
                    logger.info(f"Loaded {len(dictionaries)} dictionaries")
                except IntegrityError as e:
                    await session.rollback()
                    logger.error(f"Integrity error (maybe duplicate dictionary)")
                except Exception as e:
                    await session.rollback()
                    logger.error(f"Unexpected error during commit")

        logger.info("Import completed successfully!")
        await session.close()


if __name__ == "__main__":
    asyncio.run(load_dictionary_from_csv("data/dictionary.csv"))
