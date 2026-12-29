from fastapi import FastAPI,HTTPException
import httpx
from pydantic import BaseModel

app = FastAPI(title="InferScale Gateway")

# All available workers
workers = [ # list
    {"url" :"http://127.0.0.1:8001","active_connections" : 0}, # dictionary
    {"url" : "http://127.0.0.1:8002","active_connections" : 0},
    {"url" : "http://127.0.0.1:8003","active_connections" : 0}
]

curr_worker_idx=0

def get_least_connections_worker():
    selected_worker = min(
        workers,  # choosing the workers list
        key=lambda worker: worker["active_connections"] # selecting each worker dictionary
    )

    return selected_worker

def get_next_worker():
    global curr_worker_idx

    worker = workers[curr_worker_idx]
    curr_worker_idx = (curr_worker_idx + 1) % len(workers)

    return worker

class GenerateRequest(BaseModel):
    prompt: str

@app.get("/health")
def health():
    return{
        "service":'InferScale Gateway',
        'status': 'healthy'
    }

# Available models
@app.get("/v1/models")
def get_models():
    return{
        "object":"list",
        "data":[
            {
                "id": "inferscale-mock",
                "object": "model",
                "owned_by": "InferScale"
            }
        ]
    }

# Forward client's request to Worker-1
@app.post("/v1/chat/completions")
async def chat(request: GenerateRequest): # passing the object
    selected_worker = get_least_connections_worker()
    selected_worker["active_connections"] += 1

    try: # asynchronous operations occurs independently that means every task can occur without waiting for other task to get completed
        async with httpx.AsyncClient() as client: # It creates an HTTP client that can communicate asynchronously with other servers.
            response = await client.post( # await waits for the synchronous operation(client.post()) to finish
                f"{selected_worker['url']}/generate", # destination of post request
                json={"prompt": request.prompt}, # sends the user's prompt in JSON format
                timeout=10.0 # limits how long the gateway waits
            )

            response.raise_for_status() # status_code
            return response.json() # response in json format
    except httpx.RequestError:
            raise HTTPException(
                status_code=503, # Service Unavailable
                detail="Worker is unavailable"
            )

    except httpx.HTTPStatusError:
            raise HTTPException(
                status_code=502, # Bad Gateway,server(gateway) received invalid response
                detail="Worker returned an unsuccessful response"
            )
    finally: # executes this block whether the exception occurs or the request succeeds
         selected_worker["active_connections"] -= 1

