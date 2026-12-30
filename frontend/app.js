const params = new URLSearchParams(window.location.search)
const teamId = params.get('team')

async function loadForm() {
  const response = await fetch(`http://127.0.0.1:8000/teams/${teamId}/form`)
  const form = await response.json()

  const list = document.getElementById('matches')
  const title = document.getElementById('team-name')
  title.textContent = form.team_name
  const summary = document.getElementById('summary')
  summary.textContent = `Games: ${(form.games)}, Wins: ${(form.wins)} Losses:${(form.losses)}, Winrate ${form.winrate}`
  for (const match of form.matches) {
    const item = document.createElement('li')
    item.textContent = `${match.opponent} - ${match.score} (${match.result})`
    list.appendChild(item)
  }
}

loadForm()