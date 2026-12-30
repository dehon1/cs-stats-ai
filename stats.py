def calculate_form(team_id, matches):
    wins = 0 
    games = 0
    recent = []
    for partida in matches:
        ## procura as partidas do time
        if partida['winner_id'] == team_id:
            wins +=1
        if partida['status'] == 'finished':
            games +=1
        ## confere o oponente
        if partida['team_a_id'] == team_id:
            # opponent = partida['team_b_id']
            print(partida['team_b_id'], partida['team_b_name'])
        else:
            # opponent = partida['team_a_id']
            print(partida['team_a_id'], partida['team_a_name'])
        if partida['team_a_id'] == team_id:
            opponent_id = partida['team_b_id']
            opponent = partida['team_b_name']
            my_score = partida['team_a_score']
            opp_score = partida['team_b_score']
            # print(f'{partida['team_a_name']} {partida['team_a_score']} x {partida['team_b_score']} {partida['team_b_name']}')
        else:
            opponent_id = partida['team_a_id']
            opponent = partida['team_a_name']
            my_score = partida['team_b_score']
            opp_score = partida['team_a_score']
            # print(f'{partida['team_b_name']} {partida['team_b_score']} x {partida['team_a_score']} {partida['team_a_name']}')
        score = f'{my_score}-{opp_score}'
        if partida['winner_id'] == team_id:
            result = 'W'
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
        'team_id': team_id,
        'games': games,
        'wins': wins,
        'losses': losses,
        'winrate': winrate}