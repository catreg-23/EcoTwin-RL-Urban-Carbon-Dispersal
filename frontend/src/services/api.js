const API_BASE_URL =
  "http://127.0.0.1:8000";

async function request(
  endpoint,
  options = {}
) {
  const response = await fetch(
    `${API_BASE_URL}${endpoint}`,
    {
      headers: {
        "Content-Type":
          "application/json",
      },
      ...options,
    }
  );

  if (!response.ok) {
    throw new Error(
      `API Error ${response.status}`
    );
  }

  return response.json();
}

export function startSimulation() {
  return request(
    "/simulation/start",
    {
      method: "POST",
    }
  );
}

export function stopSimulation() {
  return request(
    "/simulation/stop",
    {
      method: "POST",
    }
  );
}

export function getSimulation() {
  return request("/simulation");
}

export function getHealth() {
  return request("/health");
}