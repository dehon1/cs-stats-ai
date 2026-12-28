from pydantic import BaseModel, Field

class Match(BaseModel):
    id: int
    slug: str
    begin_at: str | None
    winner_id: int | None = None

class Player(BaseModel):
    nickname: str
    kills: int = Field(ge=0)
    deaths: int = Field(ge=0)
    assists: int = Field(ge=0)