const params = new URLSearchParams(window.location.search)
const teamId = params.get('team')

async function loadForm() {
  const teamName = document.getElementById('team-name')
  const list = document.getElementById('matches')
  const summary = document.getElementById('summary')
  if (teamId === null){
    teamName.textContent = 'Escolha um time na URL, por exemplo ?team=3216'
    return
  }
  const response = await fetch(`http://127.0.0.1:8000/teams/${teamId}/form`)

  if (!response.ok){
    teamName.textContent = 'Time não encontrado.'
    return
  }

  const form = await response.json()
  
  teamName.textContent = form.team_name
  summary.textContent = `Games: ${(form.games)}, Wins: ${(form.wins)}, Losses: ${(form.losses)}, Winrate ${form.winrate}%`
  for (const match of form.matches) {
    const link = document.createElement('a')
    const item = document.createElement('li')
    if (match.result == 'W'){
      item.classList.add('win')
    }
    else{
      item.classList.add('loss')
    }
    link.href = `?team=${match.opponent_id}`
    link.textContent = match.opponent
    item.appendChild(link)
    item.append(` - ${match.score} (${match.result})`)
    list.appendChild(item)
  }
}

loadForm()