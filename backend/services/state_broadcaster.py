import asyncio
import json


class StateBroadcaster:

    def __init__(self):

        self.connections = set()

    async def connect(self, websocket):

        await websocket.accept()

        self.connections.add(
            websocket
        )

    def disconnect(self, websocket):

        self.connections.discard(
            websocket
        )

    async def broadcast(self, state):

        if not self.connections:
            return

        message = json.dumps(
            state
        )

        disconnected = []

        for websocket in self.connections:

            try:

                await websocket.send_text(
                    message
                )

            except Exception:

                disconnected.append(
                    websocket
                )

        for websocket in disconnected:

            self.disconnect(
                websocket
            )


broadcaster = StateBroadcaster()