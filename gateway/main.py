from fastapi import FastAPI

app = FastAPI(title="InferScale Gateway")

# check the gateway health whether it is running or not
@app.get('/health')
def health():
    return{
        'service':'inferscale gateway',
        'status': 'healthy'
    }

# tells the client about availability of models
@app.get('/v1/models') # returning list of models
def get_models():
    return{
        "object": "list",
        "data": [
            {
                'id': 'inferscale-mock',
                'object': 'model',
                'owned_by': 'InferScale'
            }
        ]
    }
