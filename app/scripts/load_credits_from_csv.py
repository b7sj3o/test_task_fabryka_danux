import csv
import asyncio
import itertools
from decimal import Decimal
from datetime import datetime

from app.domain.models import Credit
from app.core.config import settings
from sqlalchemy.exc import IntegrityError
from app.core.loggers import scripts_logger as logger
from app.infrastructure.db.session import async_session


async def load_credits_from_csv(file_path: str):
    async with async_session() as session:
        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')

            while True:
                batch = list(itertools.islice(reader, settings.batch_size))
                if not batch:
                    break

                credits = []
                for row in batch:
                    try:
                        credits.append(
                            Credit(
                                id=int(row["id"]),
                                user_id=int(row["user_id"]),
                                issuance_date=datetime.strptime(
                                    row["issuance_date"], "%d.%m.%Y"
                                ).date(),
                                return_date=datetime.strptime(
                                    row["return_date"], "%d.%m.%Y"
                                ).date(),
                                actual_return_date=datetime.strptime(
                                    row["actual_return_date"], "%d.%m.%Y"
                                ).date() if row["actual_return_date"] else None,
                                body=Decimal(row["body"]),
                                percent=Decimal(row["percent"]),
                            )
                        )
                    except Exception as e:
                        logger.error(f"Error parsing row {row}: {e}")

                session.add_all(credits)

                try:
                    await session.commit()
                    logger.info(f"Loaded {len(credits)} credits")
                except IntegrityError as e:
                    await session.rollback()
                    logger.error(f"Integrity error (maybe duplicate credit)")
                except Exception as e:
                    await session.rollback()
                    logger.error(f"Unexpected error during commit")

        logger.info("Import completed successfully!")
        await session.close()


if __name__ == "__main__":
    asyncio.run(load_credits_from_csv("data/credits.csv"))
