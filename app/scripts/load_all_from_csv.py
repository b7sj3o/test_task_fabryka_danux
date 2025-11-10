import asyncio

from app.scripts.load_credits_from_csv import load_credits_from_csv
from app.scripts.load_dictionary_from_csv import load_dictionary_from_csv
from app.scripts.load_payments_from_csv import load_payments_from_csv
from app.scripts.load_plans_from_csv import load_plans_from_csv
from app.scripts.load_users_from_csv import load_users_from_csv


async def load_all_from_csv():
    await load_dictionary_from_csv("data/dictionary.csv")
    await load_plans_from_csv("data/plans.csv")
    await load_users_from_csv("data/users.csv")
    await load_credits_from_csv("data/credits.csv")
    await load_payments_from_csv("data/payments.csv")

if __name__ == "__main__":
    asyncio.run(load_all_from_csv())