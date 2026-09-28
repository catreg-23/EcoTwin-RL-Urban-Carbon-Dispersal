from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from .simulation import Simulation


app = FastAPI(
    title="EcoTwin Urban Carbon Dispersal API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5177",
        "http://127.0.0.1:5177",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


simulation = Simulation()


@app.get("/")
async def root():
    return {
        "message": "EcoTwin Urban Carbon Dispersal API",
        "status": "online"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "backend": "connected"
    }


@app.get("/simulation")
async def get_simulation():
    return simulation.get_state()


@app.post("/simulation/start")
async def start_simulation():
    await simulation.start()

    return {
        "success": True,
        "message": "Simulation started",
        "state": simulation.get_state()
    }


@app.post("/simulation/stop")
async def stop_simulation():
    await simulation.stop()

    return {
        "success": True,
        "message": "Simulation stopped",
        "state": simulation.get_state()
    }


@app.post("/simulation/reset")
async def reset_simulation():
    await simulation.reset()

    return {
        "success": True,
        "message": "Simulation reset",
        "state": simulation.get_state()
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            await websocket.send_json(
                simulation.get_state()
            )

            await __import__("asyncio").sleep(1)

    except WebSocketDisconnect:
        pass

    except Exception:
        pass