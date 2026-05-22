from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from clinic_queue_service.websocket.connection_manager import queue_connection_manager

router = APIRouter()


@router.websocket("/ws/queue")
async def queue_websocket(websocket: WebSocket) -> None:
    """WebSocket endpoint for live queue updates.

    Clients connect once and keep this socket open. Whenever an appointment is
    created or its status changes, the backend broadcasts QUEUE_UPDATED.
    """
    await queue_connection_manager.connect(websocket)

    try:
        while True:
            # Keep the connection alive and allow clients to send harmless
            # messages such as ping/debug text. Queue updates are server-pushed.
            await websocket.receive_text()
    except WebSocketDisconnect:
        queue_connection_manager.disconnect(websocket)

