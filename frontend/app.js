async function loadForm() {
  const response = await fetch('http://127.0.0.1:8000/teams/3216/form')
  const form = await response.json()
  console.log(form)
}

loadForm()