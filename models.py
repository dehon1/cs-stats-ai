from pydantic import BaseModel


class MatchTeam(BaseModel):
    id: int
    name: str | None = None
    score: int | None = None


class Match(BaseModel):
    id: int
    status: str | None = None
    scheduled_at: str | None = None
    league: str | None = None
    tournament: str | None = None
    tier: str | None = None
    best_of: int | None = None
    teams: list[MatchTeam] = []
    winner: str | None = None
    winner_id: int | None = None


class Player(BaseModel):
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    nationality: str | None = None


class Team(BaseModel):
    id: int
    name: str | None = None
    acronym: str | None = None
    slug: str | None = None
    location: str | None = None
    image_url: str | None = None
    players: list[Player] = []

class FormMatch(BaseModel):
    date: str
    opponent: str
    opponent_id: int
    result: str
    score: str

class TeamForm(BaseModel):
    team_name: str | None = None
    team_id: int
    games: int
    wins: int
    losses: int
    winrate: float | None = None
    matches: list[FormMatch]