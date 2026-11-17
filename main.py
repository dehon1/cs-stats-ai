from fastapi import FastAPI

app = FastAPI(
    title='Cs Stats AI',
    description='Plataforma de analise estatística de Counter-Strike',
    version='0.1.0'
)

@app.get('/')
def home():
    return {
        "message": "CS Stats AI está funcionando!",
        "status": "online"
    }
@app.get("/health")
def health():
    return {
        "status":"healthy"
    }