const WS_URL = "ws://127.0.0.1:8000/ws";

let socket = null;

export function connectWebSocket(
  onMessage,
  onStatusChange
) {
  socket = new WebSocket(WS_URL);

  socket.onopen = () => {
    onStatusChange(true);
  };

  socket.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data);

      onMessage(data);
    } catch (error) {
      console.error(
        "WebSocket JSON error:",
        error
      );
    }
  };

  socket.onclose = () => {
    onStatusChange(false);

    setTimeout(() => {
      connectWebSocket(
        onMessage,
        onStatusChange
      );
    }, 2000);
  };

  socket.onerror = () => {
    onStatusChange(false);
  };

  return () => {
    if (socket) {
      socket.close();
      socket = null;
    }
  };
}