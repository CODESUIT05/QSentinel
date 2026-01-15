from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ExperimentStatus(BaseModel):
    name: str
    qber: float
    sifted: int
    abort: bool

@app.get('/health')
async def health():
    return {'status': 'ok'}

# quick endpoint mock (not live) — you can extend to return real metrics
@app.post('/status')
async def status(s: ExperimentStatus):
    return {'received': s.dict()}
