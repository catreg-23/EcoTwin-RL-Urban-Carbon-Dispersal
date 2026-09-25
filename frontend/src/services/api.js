const API_BASE_URL = "http://127.0.0.1:8000";

async function request(url, options = {}) {
  const response = await fetch(`${API_BASE_URL}${url}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });

  let data = {};

  try {
    data = await response.json();
  } catch {
    data = {};
  }

  if (!response.ok) {
    throw new Error(
      data.detail ||`Request failed: ${response.status}`
    );
  }

  return data;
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

export async function stepSimulation() {
  return request("/simulation/step", {
    method: "POST",
  });
}