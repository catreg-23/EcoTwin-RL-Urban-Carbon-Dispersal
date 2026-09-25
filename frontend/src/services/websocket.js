const WS_URL = "ws://127.0.0.1:8000/ws";

let socket = null;
let reconnectTimer = null;

export function connectWebSocket(onMessage, onStatusChange) {
  disconnectWebSocket();

  try {
    socket = new WebSocket(WS_URL);

    socket.onopen = () => {
      console.log("WebSocket connected");

      if (onStatusChange) {
        onStatusChange("connected");
      }
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);

        if (onMessage) {
          onMessage(data); 
        }
      } catch (error) {
        console.error("Invalid WebSocket message:", error);
      }
    };

    socket.onerror = (error) => {
      console.error("WebSocket error:", error);

      if (onStatusChange) {
        onStatusChange("error");
      }
    };

    socket.onclose = () => {
      console.log("WebSocket disconnected");

      if (onStatusChange) {
        onStatusChange("disconnected");
      }

      reconnectTimer = setTimeout(() => {
        connectWebSocket(onMessage, onStatusChange);
      }, 3000);
    };
  } catch (error) {
    console.error("WebSocket connection failed:", error);

    if (onStatusChange) {
      onStatusChange("error");
    }
  }
}

export function disconnectWebSocket() {
  if (reconnectTimer) {
    clearTimeout(reconnectTimer);
    reconnectTimer = null;
  }

  if (socket) {
    socket.onclose = null;
    socket.close();
    socket = null;
  }
}

export function sendWebSocketMessage(message) {
  if (socket && socket.readyState === WebSocket.OPEN) {
    socket.send(JSON.stringify(message));
    return true;
  }

  console.warn("WebSocket is not connected");
  return false;
}