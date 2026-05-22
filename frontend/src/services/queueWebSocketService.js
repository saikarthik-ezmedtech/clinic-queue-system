const queueWebSocketUrl =
  import.meta.env.VITE_QUEUE_WS_URL ?? "ws://127.0.0.1:8000/ws/queue";

export function connectQueueWebSocket({ onQueueUpdated, onError }) {
  // A WebSocket stays open so the backend can push queue events without the
  // frontend polling with repeated HTTP requests.
  const socket = new WebSocket(queueWebSocketUrl);

  socket.onmessage = (messageEvent) => {
    try {
      const message = JSON.parse(messageEvent.data);

      // The backend broadcasts this event after appointment create/status
      // changes. The UI responds by refetching the latest appointment list.
      if (message.event === "QUEUE_UPDATED") {
        onQueueUpdated();
      }
    } catch {
      onError?.("Received an invalid queue update message.");
    }
  };

  socket.onerror = () => {
    onError?.("Realtime queue connection failed.");
  };

  return socket;
}
