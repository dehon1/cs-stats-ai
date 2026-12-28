import sqlite3

def get_team_form(team_id):
    connection = sqlite3.connect('data.db')
    cursor = connection.cursor()

    cursor.execute(''' SELECT * FROM history
        WHERE team_a_id = ? OR team_b_id = ?
        ORDER BY scheduled_at DESC
        LIMIT 10 ''', (team_id, team_id))
    
    matches = cursor.fetchall()
    connection.close()
    return matches
matches = get_team_form(9999)
def calculate_form(team_id, matches):
    wins = 0 
    games = 0
    for partida in matches:
        
        if partida[7] == team_id:
            wins +=1
        if partida[1] == 'finished':
            games +=1
    losses = games - wins        
    if games != 0:
        divisao = wins/games
        winrate = round(divisao *100, 2)
    else:
        winrate= None
    return {
        'team_id': team_id,
        'games': games,
        'wins': wins,
        'losses': losses,
        'winrate': winrate}
print(calculate_form(99999, matches))

# print(contador)

# print(get_team_form(3210))

