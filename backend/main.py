import asyncio
import json
from random import random
import itertools
import math

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

# Simulation constants
WIDTH, HEIGHT = 800, 600
AGENT_COUNT = 20
AGENT_RADIUS = 5
AGENT_SPEED = 2


# Agent class
class Agent:
    def __init__(self, id):
        self.id = id
        self.x = random() * WIDTH
        self.y = random() * HEIGHT
        self.vx = (random() - 0.5) * AGENT_SPEED
        self.vy = (random() - 0.5) * AGENT_SPEED

    def update(self):
        self.x += self.vx
        self.y += self.vy

        # Bounce off walls
        if self.x < AGENT_RADIUS or self.x > WIDTH - AGENT_RADIUS:
            self.vx *= -1
        if self.y < AGENT_RADIUS or self.y > HEIGHT - AGENT_RADIUS:
            self.vy *= -1

    def to_dict(self):
        return {"id": self.id, "x": self.x, "y": self.y}


# Create agents
agents = [Agent(i) for i in range(AGENT_COUNT)]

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
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Update agent positions
            for agent in agents:
                agent.update()

            # Check for collisions between agents
            for agent1, agent2 in itertools.combinations(agents, 2):
                dx = agent1.x - agent2.x
                dy = agent1.y - agent2.y
                distance = math.sqrt(dx**2 + dy**2)
                if distance < AGENT_RADIUS * 2:
                    # Swap velocities for a simple elastic collision
                    agent1.vx, agent2.vx = agent2.vx, agent1.vx
                    agent1.vy, agent2.vy = agent2.vy, agent1.vy

            # Send agent data to frontend
            await websocket.send_text(
                json.dumps([agent.to_dict() for agent in agents])
            )

            # Simulate 60 FPS
            await asyncio.sleep(1 / 60)
    except asyncio.CancelledError:
        pass