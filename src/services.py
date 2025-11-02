import aiohttp
from src.config import settings

async def add_expense(amount, category, description=None):
    async with aiohttp.ClientSession() as session:
        payload = {
            "amount": amount,
            "category": category,
            "description": description
        }
        async with session.post(f"{settings.api_url}/expense/", json=payload) as resp:
            return await resp.json()


async def get_expenses():
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{settings.api_url}/expense/") as resp:
            return await resp.json()
