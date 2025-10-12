from fastapi import WebSocket
from typing import List


class ConnectionManger:
    def __init__(self):
        self.active_connections:List[WebSocket] = []
    
    async def connect(self,websocket: WebSocket):
        await websocket.accept()
        self.activate_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.activate_connections.remove(websocket)

    async def broadcast(self,data:dict):
        for connection in self.active_connections:
            await connection.send_json(data)


manager = ConnectionManger()