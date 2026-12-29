import os

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException
import time

load_dotenv()

BASE_URL = 'https://api.pandascore.co'
TOKEN = os.getenv('PANDASCORE_TOKEN')
TOP_TIERS = {'s', 'a', 'b'}
CACHE_TTL = 300
_cache: dict ={}

##para simplificar o json##
# simplifica o json da PandaScore
def simplify_match(m: dict) -> dict:
    tournament = m.get('tournament') or {}
    teams = [o['opponent'] for o in m.get('opponents', [])]
    scores = {r['team_id']: r['score'] for r in m.get('results', [])}
    winner = m.get('winner') or {}
    return {
        'id': m['id'],
        'status': m.get('status'),
        'scheduled_at': m.get('scheduled_at'),
        'league': (m.get('league') or {}).get('name'),
        'tournament': tournament.get('name'),
        'tier': tournament.get('tier'),
        'best_of': m.get('number_of_games'),
        'teams': [
            {'id': t['id'], 'name': t['name'], 'score': scores.get(t['id'])}
            for t in teams
        ],
        'winner': winner.get('name'),
        'winner_id': winner.get('id'),
    }

##para cuidar do token e dos erros##
async def _get(path: str, params: dict | None = None, ttl: int = CACHE_TTL):
    key = (path, tuple(sorted((params or {}).items())))
    cached = _cache.get(key)
    if cached and time.monotonic() - cached[0] < ttl:
        return cached[1]

    if not TOKEN:
        raise HTTPException(500, 'PANDASCORE_TOKEN não configurado no .env')
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(
            f'{BASE_URL}{path}',
            headers={'Authorization': f'Bearer {TOKEN}'},
            params=params,
        )
    if resp.status_code == 404:
        raise HTTPException(404, 'Não encontrado na PandaScore')
    if resp.status_code != 200:
        raise HTTPException(resp.status_code, 'Erro ao consultar a PandaScore')

    data = resp.json()
    _cache[key] = (time.monotonic(), data)
    return data



#filtra as partidas#
async def _top_matches(path: str, params: dict, limit: int, max_pages: int = 5, tiers=TOP_TIERS) -> list[dict]:
    params = {'sort': '-scheduled_at', 'filter[status]': 'finished'}
    found: list[dict] = []
    for page in range(1, max_pages + 1):
        data = await _get(path, {**params, 'per_page': 100, 'page': page})
        if not data:
            break
        found += [
            m for m in map(simplify_match, data)
            if m['tier'] in TOP_TIERS and m['scheduled_at']
        ]
        if len(found) >= limit:
            break
    return found[:limit]

##pega as partidas que vão acontecer
async def get_upcoming_matches(limit: int = 10) -> list[dict]:
    return await _top_matches('/csgo/matches/upcoming', {}, limit)

##pega as partidas que ja aconteceram##
async def get_past_matches(limit: int = 10) -> list[dict]:
    params = {'sort': '-scheduled_at', 'filter[status]': 'finished'}
    return await _top_matches('/csgo/matches/past', params, limit)

##nem sei qq eh isso##
async def get_match(match_id: str) -> dict:
    data = await _get(f'/matches/{match_id}', ttl=60)
    return simplify_match(data)

##simplificar o json do time##

def simplify_team(t: dict) -> dict:
    return {
        'id': t['id'],
        'name': t.get('name'),
        'acronym': t.get('acronym'),
        'slug': t.get('slug'),
        'location': t.get('location'),
        'image_url': t.get('image_url'),
        'players': [
            {
                'name': p.get('name'),
                'first_name': p.get('first_name'),
                'last_name': p.get('last_name'),
                'nationality': p.get('nationality'),
            }
            for p in t.get('players', [])
        ],
    }

##procurar um time pelo id##
async def get_team(team_id: str) -> dict:
    data = await _get(f'/teams/{team_id}', ttl=3600)
    return simplify_team(data)