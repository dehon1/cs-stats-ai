from pandascore import get_past_matches
import asyncio
import sqlite3

connection = sqlite3.connect('data.db')
cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS history (
match_id INTEGER PRIMARY KEY,
status TEXT,
scheduled_at TEXT,
league TEXT,
tournament TEXT,
tier TEXT,
best_of INTEGER,
winner_id INTEGER,
team_a_id INTEGER,
team_a_name TEXT,
team_a_score INTEGER,
team_b_id INTEGER,
team_b_name TEXT,
team_b_score INTEGER)
''')
partidas = asyncio.run(get_past_matches(limit=500))
for partida in partidas:
    time_a = partida['teams'][0]
    time_b = partida['teams'][1]
    cursor.execute('''
        INSERT OR IGNORE INTO history (
            match_id, status, scheduled_at, league, tournament, tier, best_of,
            winner_id, team_a_id, team_a_name, team_a_score,
            team_b_id, team_b_name, team_b_score
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        partida['id'],
        partida['status'],
        partida['scheduled_at'],
        partida['league'],
        partida['tournament'],
        partida['tier'],
        partida['best_of'],
        partida['winner_id'],
        time_a['id'],
        time_a['name'],
        time_a['score'],
        time_b['id'],
        time_b['name'],
        time_b['score'],
    ))
connection.commit()
connection.close()