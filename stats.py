def calculate_form(team_id, matches):
    wins = 0 
    games = 0
    recent = []
    team_name = None
    for partida in matches:
        ## conta as partidas dos times
        if partida['status'] == 'finished':
            games +=1
        
        if partida['team_a_id'] == team_id:
            team_name = partida['team_a_name']
            opponent_id = partida['team_b_id']
            opponent = partida['team_b_name']
            my_score = partida['team_a_score']
            opp_score = partida['team_b_score']
        else:
            team_name = partida['team_b_name']
            opponent_id = partida['team_a_id']
            opponent = partida['team_a_name']
            my_score = partida['team_b_score']
            opp_score = partida['team_a_score']
        score = f'{my_score}-{opp_score}'
        if partida['winner_id'] == team_id:
            result = 'W'
            wins +=1
        else:
            result = 'L'
        recent.append({
            'date': partida['scheduled_at'],
            'opponent_id': opponent_id,
            'opponent': opponent,
            'result': result,
            'score': score,
        })
    losses = games - wins
    if games != 0:
        divisao = wins/games
        winrate = round(divisao *100, 2)
    else:
        winrate= None
    return {
        'team_name': team_name,
        'team_id': team_id,
        'games': games,
        'wins': wins,
        'losses': losses,
        'winrate': winrate,
        'matches':recent}