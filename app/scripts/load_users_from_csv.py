import csv
import asyncio
import itertools
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from app.domain.models import User
from app.core.config import settings
from app.core.loggers import scripts_logger as logger
from app.infrastructure.db.session import async_session


async def load_users_from_csv(file_path: str):
    async with async_session() as session:
        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')

            while True:
                batch = list(itertools.islice(reader, settings.batch_size))
                if not batch:
                    break

                users = []
                for row in batch:
                    try:
                        users.append(
                            User(
                                id=int(row["id"]),
                                login=row["login"],
                                registration_date=datetime.strptime(
                                    row["registration_date"], "%d.%m.%Y"
                                ).date(),
                            )
                        )
                    except Exception as e:
                        logger.error(f"Error parsing row {row}: {e}")

                session.add_all(users)

                try:
                    await session.commit()
                    logger.info(f"Loaded {len(users)} users")
                except IntegrityError as e:
                    await session.rollback()
                    logger.error(f"Integrity error (maybe duplicate user)")
                except Exception as e:
                    await session.rollback()
                    logger.error(f"Unexpected error during commit")

        logger.info("Import completed successfully!")
        await session.close()


if __name__ == "__main__":
    asyncio.run(load_users_from_csv("data/users.csv"))
