                 Client
                   |
                   |
                   v
           InferScale Gateway
                   |
                   |
  -----------------------------------
  |                |                |
  v                v                v
Worker1         Worker2          Worker3

# Architecture of folder
InferScale/
│
├── gateway/
│   └── main.py          
│
├── mock_worker/
│   └── main.py
│
└── requirements.txt

### During commands:

•*uvicorn* -> starts our FastAPI server
•*:app* -> uses the FastAPI object named app  
•*--reload* -> restarts the server when code changes   
•*--port 8000* -> runs the gateway on port 8000

- Gateway will decide which worker receives each request

Phase------What we'll build
1	     Three mock AI workers
2	     Basic FastAPI gateway
3	     Gateway-to-worker communication using HTTPX
4	     Streaming responses
5	     Worker pool and health monitoring
6	     Round-robin and least-connections
7	     Backpressure and retries
8	     Caching and metrics
9	     Testing and Docker Compose
10	     Experiments, reports and innovation

->A Virtual Environment (venv) in Python is used to create an isolated environment for a particular project, where you can install and manage Python libraries independently.

Suppose you are working on two projects:
- Project A: Uses FastAPI version 0.100.
- Project B: Uses FastAPI version 0.115.
If you install both versions globally, you may encounter dependency conflicts.

## -> install the required libraries:
fastapi,uvicorn,httpx,pydantic

## -> Create folders:
-gateway
-mock_worker(would be doing work in this folder)

# Building our first mock worker:

for the restaurant:
- gateway is the waiter
- worker is the kitchen
- client is the customer

waiter sends an order to the kitchen and kitchen prepares the order then returns the result

*Steps:*
-Creating two endpoints (get and post)
-> *get* is for checking health of workers
-> *post* is for accepting the user request and let the waiter know which worker is responding by returning dictionary 
{
  'worker': 'worker-1','response':f"AI response for: {request.prompt}"
}

# Need of multiple workers(3):
-> imagine 100 client send requests to this single worker,If the worker can handle only a limited number of requests efficiently, requests may start waiting. If the worker crashes, nobody can receive responses from it.

->Here it comes,what if we had 3 workers instead:

Now the gateway can distribute requests between the three workers.

For example:
- Request 1 → Worker 1
- Request 2 → Worker 2
- Request 3 → Worker 3
- Request 4 → Worker 1

->this is the foundation of load balancing in which instead of sending all requests to a particular server,a load balancer distributes them.
![img](load.png)

*Gateway decides which worker should generate the AI response.*

->Gateway would have some address and every worker would have different ports.

Now we would use worker id as well to identify which worker has sent us the response like this:

{
  'worker':'worker-2',
  'status':'healthy'
}

# Environment variables:
-> these are data which are stored in the same environment the program runs but outside the program code so that variable would be used but the actual password,API key would not get leaked.
->In laptop, values might come from a 
'.env' file which never gets committed

-> In production, hosting platform sets them

What we created	          Actual purpose in InferScale
      |                              |
mock_worker/main.py---Defines how a worker 
                      receives and processes requests
Three instances-------Allows requests 
                      to be distributed
Different ports-------Lets gateway 
                      contact each worker independently
WORKER_ID-------------Identifies which 
                      worker processed a request
/generate-------------Gives the gateway 
                      an endpoint to send AI requests to
/health---------------Allows the gateway 
                      to check worker availability

## Create three mock workers and run:

by doing some changes and using environmental variables in which worker id would be there--->assign the worker id through terminal and assign the port number as well to them as follows:

Terminal-----------Set environment variable
CMD----------------set WORKER_ID=worker-1
PowerShell---------$env:WORKER_ID="worker-1"

For CMD:
//----for worker 1----//
set WORKER_ID=worker-1
uvicorn mock_worker.main:app --port 8001

//-----for worker 2-----//
set WORKER_ID=worker-2
uvicorn mock_worker.main:app --port 8002

//-----for worker 3------//
set WORKER_ID=worker-3
uvicorn mock_worker.main:app --port 8003

## The Gateway
- mock_worker/ contains the code that processes requests.
- gateway/ contains the code that receives client requests and coordinates workers.

-> we would create two end points:

*/health*-> to check the health of gateway whether it is running

*/v1/models*-> our gateway would respond with the list of available models (AI models would be implemented further).

Our next implementation will look like:

        Client
          |
          v
Gateway — receives request
          |
          v
HTTPX — forwards request
          |
          v
Worker 1 — generates response
          |
          v
Gateway — returns response to client

•FastAPI-->Creates a server that receives requests
•HTTPX--->Allows Python to send requests to another server

-Our gateway needs both responsibilities

->We'll add a Pydantic model because we need to define what information the client must send.

## run all the worker servers (1,2,3)

## connect the gateway to any of the worker through URL which could be varied when needed (port number variation)

## Round Robin Algo:
-> now we won't be using workers manually, round robin would be used to distribute the incoming requests in the following sequence :


Request 1-> Worker1
Request 2-> Worker2
Request 3-> Worker3
Request 4-> Worker1
Request 5-> Worker2
Request 6-> Worker3
      .
      .
      .

-> make some changes in code add a list of worker URLs and some other changes:

-create a function which gives us the index of next worker and repeats the indices using (worker_idx+1) % len(worker).

## Least Connections Selection Logic:
->Imagine three workers:
- Worker 1 is currently processing 5 requests.
- Worker 2 is currently processing 1 request.
- Worker 3 is currently processing 3 requests.

• Round robin may send the next request to worker 1, even though it is already busy

--> Here, least connection checks the active workload and decide which worker should have the next request.

# Implementation of Least Connections:
-> Now instead of just creating list of worker urls, we would also keep the track of active connections.

*url*------------------>  Where the worker is located
*active_connections*--->	How many requests it is currently handling

- whenever each worker gets a request, we would increment the connections
workers (LIST)
    |
    |---- [0] → worker (DICTIONARY)
    |               |-- url: Worker 1
    |               |-- active_connections: 10
    |
    |---- [1] → worker (DICTIONARY)
    |               |-- url: Worker 2
    |               |-- active_connections: 5
    |
    |---- [2] → worker (DICTIONARY)
                    |-- url: Worker 3
                    |-- active_connections: 8

##  Limitation in least connections:
->suppose multiple requests arrive at an almost same instant,now the changes in active connections would be performed so quickly and there is high probability that a worker would be performing the operation on outdated information.
-----Concurrency

-Soln:
*asyncio.lock*-----python concept,'asyncio' module helps us to manage asynchronous operations including locks

# Idea:
- only one request should be allowed to make changes at a time
# changes:
- make the functions async so that async lock would work,lock is smthng which is required to do some changes if any request doesn't have lock then it can't make the changes