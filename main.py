from fastapi import FastAPI, Query

from models import Match, Team
from pandascore import _get, get_match, get_past_matches, get_upcoming_matches,get_team

app = FastAPI(title='CS Stats AI')


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.get('/matches/upcoming', response_model=list[Match])
async def upcoming_matches():
    return await get_upcoming_matches()

@app.get('/matches/past', response_model=list[Match])
async def past_matches(limit: int = Query(10, ge=1, le=50)):
    return await get_past_matches(limit)

@app.get('/matches/{match_id}', response_model=Match)
async def match_detail(match_id: str):
    return await get_match(match_id)

@app.get('/teams/{team_id}', response_model=Team)
async def team_detail(team_id: str):
    return await get_team(team_id)