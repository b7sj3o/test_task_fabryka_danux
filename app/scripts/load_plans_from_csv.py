import csv
import asyncio
import itertools
from decimal import Decimal
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from app.domain.models import Plan
from app.core.config import settings
from app.core.loggers import scripts_logger as logger
from app.infrastructure.db.session import async_session


async def load_plans_from_csv(file_path: str):
    async with async_session() as session:
        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')

            while True:
                batch = list(itertools.islice(reader, settings.batch_size))
                if not batch:
                    break

                plans = []
                for row in batch:
                    try:
                        plans.append(
                            Plan(
                                id=int(row["id"]),
                                period=datetime.strptime(row["period"], "%d.%m.%Y").date(),
                                sum=Decimal(row["sum"]),
                                category_id=int(row["category_id"]),
                            )
                        )
                    except Exception as e:
                        logger.error(f"Error parsing row {row}: {e}")

                session.add_all(plans)

                try:
                    await session.commit()
                    logger.info(f"Loaded {len(plans)} plans")
                except IntegrityError as e:
                    await session.rollback()
                    logger.error(f"Integrity error (maybe duplicate plan)")
                except Exception as e:
                    await session.rollback()
                    logger.error(f"Unexpected error during commit: {e}")

        logger.info("Import completed successfully!")
        await session.close()


if __name__ == "__main__":
    asyncio.run(load_plans_from_csv("data/plans.csv"))
