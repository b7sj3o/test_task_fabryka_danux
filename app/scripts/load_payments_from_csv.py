import csv
import asyncio
import itertools
from decimal import Decimal
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.domain.models import Payment
from app.core.loggers import scripts_logger as logger
from app.infrastructure.db.session import async_session


async def load_payments_from_csv(file_path: str):
    async with async_session() as session:
        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')

            while True:
                batch = list(itertools.islice(reader, settings.batch_size))
                if not batch:
                    break

                payments = []
                for row in batch:
                    try:
                        payments.append(
                            Payment(
                                id=int(row["id"]),
                                sum=Decimal(row["sum"]),
                                payment_date=datetime.strptime(
                                    row["payment_date"], "%d.%m.%Y"
                                ).date(),
                                credit_id=int(row["credit_id"]),
                                type_id=int(row["type_id"]),
                            )
                        )
                    except Exception as e:
                        logger.error(f"Error parsing row {row}: {e}")

                session.add_all(payments)

                try:
                    await session.commit()
                    logger.info(f"Loaded {len(payments)} payments")
                except IntegrityError as e:
                    await session.rollback()
                    logger.error(f"Integrity error (maybe duplicate payment)")
                except Exception as e:
                    await session.rollback()
                    logger.error(f"Unexpected error during commit")

        logger.info("Import completed successfully!")
        await session.close()


if __name__ == "__main__":
    asyncio.run(load_payments_from_csv("data/payments.csv"))
