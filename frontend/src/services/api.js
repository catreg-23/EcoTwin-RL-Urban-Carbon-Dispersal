const API_BASE_URL = "http://127.0.0.1:8000";

async function request(url, options = {}) {
  const response = await fetch(`${API_BASE_URL}${url}`, {
    headers: {
      "Content-Type": "application/json",
    },
    ...options,
  });

  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }

  return response.json();
}

export async function getHealth() {
  return request("/health");
}

export async function getSimulation() {
  return request("/simulation");
}

export async function startSimulation() {
  return request("/simulation/start", {
    method: "POST",
  });
}

export async function stopSimulation() {
  return request("/simulation/stop", {
    method: "POST",
  });
}

export async function resetSimulation() {
  return request("/simulation/reset", {
    method: "POST",
  });
}