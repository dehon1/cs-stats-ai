from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import Match, Team, TeamForm
from pandascore import get_match, get_past_matches, get_upcoming_matches,get_team
from stats import calculate_form
from database import get_team_form

app = FastAPI(title='CS Stats AI')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://127.0.0.1:5500'],
    allow_methods=['GET'],
    allow_headers=['*'],
)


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

@app.get('/teams/{team_id}/form', response_model=TeamForm)
def team_form(team_id: int):
    matches = get_team_form(team_id)
    form = calculate_form(team_id, matches)
    if form['games'] == 0:
        raise HTTPException(status_code=404, detail='Nenhuma partida encontrada para esse time')
    return form