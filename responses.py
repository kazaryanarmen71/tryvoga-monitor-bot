import asyncio
import pprint
from aiohttp import ClientSession
import config

BASE_URL = "https://api.ukrainealarm.com"
HEADERS = {
    "Accept": "application/json",
    "Authorization": config.ALARM_API_KEY
}

EXCLUDED_NAMES = {
    "Автономна Республіка Крим",
    "м. Запоріжжя",
    "м. Миколаїв",
    "Запоріжжя",
    "Миколаїв"
}

OBLASTS = {}
DISTRICTS = {}

async def parse_regions():
    async with ClientSession() as session:
        async with session.get(f"{BASE_URL}/api/v3/regions", headers=HEADERS) as response:
            response.raise_for_status()
            data = await response.json()

            for state in data.get("states", []):
                oblast_id = state["regionId"]
                oblast_name = state["regionName"].strip()

                # Відсіюємо тестовий регіон, Крим та окремі міста
                if "тест" in oblast_name.lower() or oblast_name in EXCLUDED_NAMES:
                    continue

                # 1. Перший словник: ID області -> назва області
                OBLASTS[oblast_id] = oblast_name

                # 2. Другий словник: ID області -> назва області + її райони
                DISTRICTS[oblast_id] = {
                    "oblast_name": oblast_name,
                    "districts": {}
                }

                for district in state.get("regionChildIds", []):
                    district_id = district["regionId"]
                    district_name = district["regionName"].strip()
                    DISTRICTS[oblast_id]["districts"][district_id] = district_name

    # Виводимо як валідний Python-код (через pprint), щоб можна було скопіювати
    print("OBLASTS =", pprint.pformat(OBLASTS, sort_dicts=False))
    print("\nDISTRICTS =", pprint.pformat(DISTRICTS, sort_dicts=False))

if __name__ == "__main__":
    asyncio.run(parse_regions())