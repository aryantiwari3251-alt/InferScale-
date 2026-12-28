import os

from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

# identify which worker instance is running
WORKER_ID = os.getenv("WORKER_ID","worker-1")

class GenerateRequest(BaseModel):
    prompt: str

# health check endpoint
@app.get('/health')
def chk_health():
    return {
        'worker':WORKER_ID,
        'status': 'healthy'
        }

@app.post('/generate')
def generate(request: GenerateRequest):
    return {
        'worker':WORKER_ID,
        'response': f"Mock AI response for: {request.prompt}"
    }
