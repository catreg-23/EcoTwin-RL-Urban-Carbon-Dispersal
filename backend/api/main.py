from __future__ import annotations

import asyncio

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from .simulation import simulation


app = FastAPI(
    title="EcoTwin Urban Carbon Dispersal API",
    version="1.0.0",
)


# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5177",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5177",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------
# ROOT
# ---------------------------------------------------------

@app.get("/")
async def root():
    return {
        "message": "EcoTwin backend is running",
        "status": "ok",
    }


# ---------------------------------------------------------
# HEALTH
# ---------------------------------------------------------

@app.get("/health")
async def health():
    return {
        "status": "healthy",
    }


# ---------------------------------------------------------
# GET SIMULATION STATE
# ---------------------------------------------------------

@app.get("/simulation")
async def get_simulation():
    return simulation.get_state()


# ---------------------------------------------------------
# START SIMULATION
# ---------------------------------------------------------

@app.post("/simulation/start")
async def start_simulation():
    return simulation.start()


# ---------------------------------------------------------
# STOP SIMULATION
# ---------------------------------------------------------

@app.post("/simulation/stop")
async def stop_simulation():
    return simulation.stop()


# ---------------------------------------------------------
# RESET SIMULATION
# ---------------------------------------------------------

@app.post("/simulation/reset")
async def reset_simulation():
    return simulation.reset()


# ---------------------------------------------------------
# STEP SIMULATION
# ---------------------------------------------------------

@app.post("/simulation/step")
async def step_simulation():
    return simulation.step_simulation()


# ---------------------------------------------------------
# UPDATE SIMULATION
# ---------------------------------------------------------

@app.post("/simulation/update")
async def update_simulation():
    return simulation.update()


# ---------------------------------------------------------
# WEBSOCKET
# ---------------------------------------------------------

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:

            if simulation.running:
                simulation.step_simulation()

            await websocket.send_json(
                simulation.get_state()
            )

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        print("WebSocket client disconnected")


# ---------------------------------------------------------
# RUN DIRECTLY
# ---------------------------------------------------------

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "backend.api.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )