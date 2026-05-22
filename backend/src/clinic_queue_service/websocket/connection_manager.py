from fastapi import WebSocket


class QueueConnectionManager:
    """Tracks active queue WebSocket clients and broadcasts queue events."""

    def __init__(self) -> None:
        # Each connected dashboard/tab gets one WebSocket stored here.
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        """Accept a new WebSocket client and remember it for future broadcasts."""
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        """Remove a WebSocket client when it leaves or the connection breaks."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict) -> None:
        """Send a message to every connected queue client.

        Realtime flow: appointment service changes queue data, then calls this
        method so every open dashboard can refresh its queue state.
        """
        disconnected_clients: list[WebSocket] = []

        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except RuntimeError:
                disconnected_clients.append(connection)

        for connection in disconnected_clients:
            self.disconnect(connection)


queue_connection_manager = QueueConnectionManager()

