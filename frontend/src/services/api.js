const API_URL = "http://127.0.0.1:8000";

export async function getHealth() {
  const response = await fetch(
    `${API_URL}`/health
  );

  if (!response.ok) {
    throw new Error("Backend health check failed");
  }

  return response.json();
}


export async function getSimulation() {
  const response = await fetch(
    `${API_URL}`/simulation
  );

  if (!response.ok) {
    throw new Error("Unable to get simulation");
  }

  return response.json();
}


export async function startSimulation() {
  const response = await fetch(
    `${API_URL}`/simulation/start,
    {
      method: "POST"
    }
  );

  if (!response.ok) {
    throw new Error("Unable to start simulation");
  }

  return response.json();
}


export async function stopSimulation() {
  const response = await fetch(
    `${API_URL}`/simulation/stop,
    {
      method: "POST"
    }
  );

  if (!response.ok) {
    throw new Error("Unable to stop simulation");
  }

  return response.json();
}


export async function resetSimulation() {
  const response = await fetch(
    `${API_URL}`/simulation/reset,
    {
      method: "POST"
    }
  );

  if (!response.ok) {
    throw new Error("Unable to reset simulation");
  }

  return response.json();
}