async function loadForm() {
  const response = await fetch('http://127.0.0.1:8000/teams/3216/form')
  const form = await response.json()

  const list = document.getElementById('matches')
  const title = document.getElementById('team-name')
  title.textContent = form.team_name
  for (const match of form.matches) {
    const item = document.createElement('li')
    item.textContent = `${match.opponent} - ${match.score} (${match.result})`
    list.appendChild(item)
  }
}

loadForm()