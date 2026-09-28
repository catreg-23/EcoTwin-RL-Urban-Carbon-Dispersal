const WS_URL = "ws://127.0.0.1:8000/ws";

export function connectWebSocket(onMessage, onStatusChange) {
  let socket;
  let stopped = false;
  let reconnectTimer;

  function connect() {
    if (stopped) return;

    socket = new WebSocket(WS_URL);

    socket.onopen = () => {
      console.log("WebSocket connected");
      onStatusChange?.(true);
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        onMessage?.(data);
      } catch (error) {
        console.error("WebSocket JSON error:", error);
      }
    };

    socket.onerror = () => {
      onStatusChange?.(false);
    };

    socket.onclose = () => {
      onStatusChange?.(false);

      if (!stopped) {
        reconnectTimer = setTimeout(connect, 2000);
      }
    };
  }

  connect();

  return () => {
    stopped = true;

    if (reconnectTimer) {
      clearTimeout(reconnectTimer);
    }

    if (socket) {
      socket.close();
    }
  };
}