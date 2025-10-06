import asyncio
import json
from random import random

from fastapi import FastAPI, WebSocket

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


# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Update agent positions
            for agent in agents:
                agent.update()

            # Send agent data to frontend
            await websocket.send_text(
                json.dumps([agent.to_dict() for agent in agents])
            )

            # Simulate 60 FPS
            await asyncio.sleep(1 / 60)
    except asyncio.CancelledError:
        pass