import json
from typing import Dict
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, ticker: str):
        await websocket.accept()
        self.active_connections[ticker] = websocket

    def disconnect(self, ticker: str):
        if ticker in self.active_connections:
            del self.active_connections[ticker]

    async def send_personal_message(self, message: dict, ticker: str):
        if ticker in self.active_connections:
            await self.active_connections[ticker].send_text(json.dumps(message))

manager = ConnectionManager()
