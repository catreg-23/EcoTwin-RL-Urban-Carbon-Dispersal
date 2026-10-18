const WS_URL =
  "ws://127.0.0.1:8000/ws";

let socket = null;

export function connectWebSocket(
  onMessage,
  onStatusChange
) {
  socket = new WebSocket(WS_URL);

  socket.onopen = () => {
    console.log(
      "EcoTwin WebSocket connected"
    );

    onStatusChange(true);
  };

  socket.onmessage = (event) => {
    try {
      const data =
        JSON.parse(event.data);

      onMessage(data);
    } catch (error) {
      console.error(
        "WebSocket message error:",
        error
      );
    }
  };

  socket.onclose = () => {
    onStatusChange(false);
  };

  socket.onerror = (error) => {
    console.error(
      "WebSocket error:",
      error
    );

    onStatusChange(false);
  };

  return socket;
}

export function disconnectWebSocket() {
  if (socket) {
    socket.close();
    socket = null;
  }
}