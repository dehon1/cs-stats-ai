def calculate_form(team_id, matches):
    wins = 0 
    games = 0
    for partida in matches:
        
        if partida['winner_id'] == team_id:
            wins +=1
        if partida['status'] == 'finished':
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