from dataclasses import dataclass
from typing import Tuple
from random import randrange, random
from genes import Genome
from brain import Brain

@dataclass
class NewAgent:
    coord: Tuple
    mutation_proability: float = 0.001
    energy: float = 1.0
    agent_type: str = "prey"

    def __post_init__(self):
        self.genome = Genome()
        self.brain = Brain(self.genome)

    def execute(self):
        decisions = self.brain.execute(self.state())
        self.update_state(decisions)

    def update_state(self, decisions):
        x, y = self.coord
        if decisions:
            for k, v in decisions.items():
                if v > 0.5:
                    if str(k) == "move_left":
                        x = x - 1 if x > 0 else x
                    elif str(k) == "move_right":
                        x = x + 1 if x < 128 else x
                    elif str(k) == "move_back":
                        y = y + 1 if y < 128 else y
                    elif str(k) == "move_forward":
                        y = y - 1 if y > 0 else y
            self.coord = (x, y)
        self.energy -= 0.01

    def state(self):
        return {"coord": self.coord}

    def mutate(self):
        for gene in self.genome.genes:
            gene.mutate(self.mutation_proability)

    def die(self):
        pass

    def duplicate(self):
        self.mutate()

    def set_coordinates(self, x, y):
        self.coord = (x, y)

    @property
    def coord(self):
        return self.__coord

    @coord.setter
    def coord(self, val):
        x, y = val
        x = 0 if x < 0 else x
        y = 0 if y < 0 else y
        self.__coord = (x, y)

    def to_dict(self):
        return {"id": id(self), "x": self.coord[0], "y": self.coord[1], "energy": self.energy, "type": self.agent_type}

class Predator(NewAgent):
    def __init__(self, coord: Tuple, mutation_proability: float = 0.001, energy: float = 1.0):
        super().__init__(coord, mutation_proability, energy, agent_type="predator")

class Prey(NewAgent):
    def __init__(self, coord: Tuple, mutation_proability: float = 0.001, energy: float = 1.0):
        super().__init__(coord, mutation_proability, energy, agent_type="prey")

@dataclass
class NewWorld:
    n_agents: int
    _x_size: int = 128
    _y_size: int = 128
    life_time: int = 100
    time_step: int = 0
    simulation_type: str = "basic_evolution"

    def __post_init__(self):
        if self.simulation_type == "predator_prey":
            self.agents = [
                Predator(coord=(randrange(self._x_size), randrange(self._y_size)))
                for _ in range(int(self.n_agents * 0.1))
            ]
            self.agents.extend([
                Prey(coord=(randrange(self._x_size), randrange(self._y_size)))
                for _ in range(int(self.n_agents * 0.9))
            ])
        else:
            self.agents = [
                NewAgent(coord=(randrange(self._x_size), randrange(self._y_size)))
                for _ in range(self.n_agents)
            ]
        if self.simulation_type == "resource_scarcity":
            self.food = [(randrange(self._x_size), randrange(self._y_size)) for _ in range(self.n_agents)]

    def get_state(self) -> list:
        state = [agent.to_dict() for agent in self.agents]
        if self.simulation_type == "resource_scarcity":
            state.extend([{"id": f"food_{i}", "x": f[0], "y": f[1], "type": "food"} for i, f in enumerate(self.food)])
        return state

    def update(self):
        if self.simulation_type == "basic_evolution":
            self.basic_evolution_update()
        elif self.simulation_type == "resource_scarcity":
            self.resource_scarcity_update()
        elif self.simulation_type == "predator_prey":
            self.predator_prey_update()
        self.time_step += 1

    def basic_evolution_update(self):
        if self.time_step % self.life_time == 0:
            for agent in self.agents:
                if agent.coord[0] < self._x_size / 2:
                    agent.duplicate()
                else:
                    self.agents.remove(agent)
        else:
            for agent in self.agents:
                agent.execute()

    def resource_scarcity_update(self):
        for agent in self.agents:
            agent.execute()
            for i, food in enumerate(self.food):
                if abs(agent.coord[0] - food[0]) < 2 and abs(agent.coord[1] - food[1]) < 2:
                    agent.energy += 0.5
                    self.food.pop(i)
                    self.food.append((randrange(self._x_size), randrange(self._y_size)))
            if agent.energy <= 0:
                self.agents.remove(agent)
            elif agent.energy >= 1.5:
                agent.energy = 1.0
                self.agents.append(NewAgent(coord=agent.coord))

    def predator_prey_update(self):
        predators = [agent for agent in self.agents if agent.agent_type == "predator"]
        prey = [agent for agent in self.agents if agent.agent_type == "prey"]

        for predator in predators:
            predator.execute()
            for p in prey:
                if abs(predator.coord[0] - p.coord[0]) < 2 and abs(predator.coord[1] - p.coord[1]) < 2:
                    predator.energy += 0.8
                    prey.remove(p)
            if predator.energy <= 0:
                predators.remove(predator)
            elif predator.energy >= 1.5:
                predator.energy = 1.0
                predators.append(Predator(coord=predator.coord))

        for p in prey:
            p.execute()
            if p.energy <= 0:
                prey.remove(p)
            elif p.energy >= 1.2:
                p.energy = 1.0
                prey.append(Prey(coord=p.coord))

        self.agents = predators + prey

@dataclass
class NewSim:
    n_agents: int = 5000
    max_time_steps: int = 10000
    x_size: int = 128
    y_size: int = 128
    simulation_type: str = "basic_evolution"

    def __post_init__(self):
        self.world = NewWorld(self.n_agents, self.x_size, self.y_size, simulation_type=self.simulation_type)

    def run_step(self):
        self.world.update()
        return self.world.get_state()