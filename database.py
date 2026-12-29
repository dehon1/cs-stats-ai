import sqlite3

def get_team_form(team_id):
    connection = sqlite3.connect('data.db')
    connection.row_factory =  sqlite3.Row
    cursor = connection.cursor()

    cursor.execute(''' SELECT * FROM history
        WHERE team_a_id = ? OR team_b_id = ?
        ORDER BY scheduled_at DESC
        LIMIT 10 ''', (team_id, team_id))
    
    partidas = cursor.fetchall()
    connection.close()
    return partidas