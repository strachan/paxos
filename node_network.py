import asyncio
import random
from typing import Callable, Dict


class Node:
    def __init__(self, node_id, network):
        self.node_id = node_id
        self.network = network

    def log(self, message):
        print(f"[{self.node_id}]: {message}")


class Network:
    def __init__(self, drop_rate: float = 0.0, delay_range=(0.1, 0.5)):
        self.nodes: Dict[str, Callable] = {}
        self.drop_rate = drop_rate
        self.delay_range = delay_range

    def register(self, node_id: str, handler: Callable):
        self.nodes[node_id] = handler

    async def send(self, node_id: str, message):
        if random.random() < self.drop_rate:
            print(f"[NETWORK] DROPPED: {node_id} <- {type(message).__name__}")

        await asyncio.sleep(random.uniform(*self.delay_range))
        if node_id in self.nodes:
            await self.nodes[node_id](message)
