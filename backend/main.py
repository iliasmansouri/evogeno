import asyncio
import json
from fastapi import FastAPI, WebSocket, Query
from fastapi.middleware.cors import CORSMiddleware
from new_simulator import NewSim

# FastAPI app
app = FastAPI()

# CORS middleware
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket,
    n_agents: int = Query(5000, alias="nAgents"),
    x_size: int = Query(128, alias="xSize"),
    y_size: int = Query(128, alias="ySize"),
    simulation_type: str = Query("basic_evolution", alias="simulationType"),
):
    await websocket.accept()
    sim = NewSim(n_agents=n_agents, x_size=x_size, y_size=y_size, simulation_type=simulation_type)
    try:
        while True:
            # Run one step of the simulation
            agent_data = sim.run_step()

            # Send agent data to frontend
            await websocket.send_text(json.dumps(agent_data))

            # Simulate 60 FPS
            await asyncio.sleep(1 / 60)
    except asyncio.CancelledError:
        pass