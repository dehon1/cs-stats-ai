import os

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException

load_dotenv()

BASE_URL = "https://api.pandascore.co"
TOKEN = os.getenv("PANDASCORE_TOKEN")
TOP_TIERS = {"s", "a", "b"}


def simplify_match(m: dict) -> dict:
    tournament = m.get("tournament") or {}
    return {
        "id": m["id"],
        "scheduled_at": m["scheduled_at"],
        "league": (m.get("league") or {}).get("name"),
        "tournament": tournament.get("name"),
        "tier": tournament.get("tier"),
        "best_of": m.get("number_of_games"),
        "teams": [o["opponent"]["name"] for o in m.get("opponents", [])],
    }


async def get_upcoming_matches(limit: int = 10) -> list[dict]:
    if not TOKEN:
        raise HTTPException(500, "PANDASCORE_TOKEN não configurado no .env")
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(
            f"{BASE_URL}/csgo/matches/upcoming",
            headers={"Authorization": f"Bearer {TOKEN}"},
            params={"per_page": 100},
        )
    if resp.status_code != 200:
        raise HTTPException(resp.status_code, "Erro ao consultar a PandaScore")
    matches = [simplify_match(m) for m in resp.json()]
    return [m for m in matches if m["tier"] in TOP_TIERS][:limit]