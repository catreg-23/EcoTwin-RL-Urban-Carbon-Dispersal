import asyncio
import copy
import os
import threading
from pathlib import Path

import traci
import sumolib
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# --------------------------------------------------
# EcoTwin: Reinforcement Learning for Urban Carbon
# Dispersal
# --------------------------------------------------

app = FastAPI(
    title="EcoTwin Urban Carbon Dispersal API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SUMO_CONFIG = PROJECT_ROOT / "sumo" / "config" / "ecotwin.sumocfg"

MAX_SIM_TIME = 3600

state_lock = threading.Lock()
stop_event = threading.Event()
simulation_thread = None
main_loop = None
clients = set()

state = {
    "status": "stopped",
    "time": 0,
    "vehicle_count": 0,
    "moving_vehicles": 0,
    "stopped_vehicles": 0,
    "total_co2": 0.0,
    "co2_rate": 0.0,
    "waiting_time": 0.0,
    "average_speed": 0.0,
    "vehicles": [],
    "signals": [],
    "roads": [],
    "bounds": {
        "minX": 0,
        "minY": 0,
        "maxX": 200,
        "maxY": 200,
    },
    "error": None,
}


def get_state():
    with state_lock:
        return copy.deepcopy(state)


def update_state(**values):
    with state_lock:
        state.update(values)
        snapshot = copy.deepcopy(state)

    if main_loop is not None and main_loop.is_running():
        def schedule_broadcast():
            asyncio.create_task(broadcast(snapshot))

        main_loop.call_soon_threadsafe(schedule_broadcast)


async def broadcast(message):
    disconnected = []

    for client in list(clients):
        try:
            await client.send_json(message)
        except Exception:
            disconnected.append(client)

    for client in disconnected:
        clients.discard(client)


def get_roads():
    roads = []

    for edge in traci.edge.getIDList():
        try:
            shape = traci.lane.getShape(
                traci.edge.getLaneID(edge, 0)
            )

            if len(shape) >= 2:
                roads.append({
                    "id": edge,
                    "points": [
                        [float(x), float(y)]
                        for x, y in shape
                    ],
                })
        except Exception:
            continue

    return roads


def collect_simulation_data(total_co2):
    vehicle_ids = traci.vehicle.getIDList()

    vehicles = []
    moving = 0
    stopped = 0
    co2_rate_mg = 0.0
    waiting_time = 0.0
    speed_sum = 0.0

    for vehicle_id in vehicle_ids:
        try:
            x, y = traci.vehicle.getPosition(vehicle_id)
            speed = traci.vehicle.getSpeed(vehicle_id)

            # SUMO reports CO2 emission in mg/s.
            co2_mg = traci.vehicle.getCO2Emission(vehicle_id)
            co2_rate_mg += max(0.0, co2_mg)

            waiting_time += traci.vehicle.getWaitingTime(
                vehicle_id
            )
            speed_sum += speed

            if speed > 0.1:
                moving += 1
            else:
                stopped += 1

            vehicles.append({
                "id": vehicle_id,
                "x": float(x),
                "y": float(y),
                "speed": round(float(speed), 3),
                "co2": round(float(co2_mg), 3),
            })

        except Exception:
            continue

    signals = []

    for signal_id in traci.trafficlight.getIDList():
        try:
            x, y = traci.trafficlight.getPosition(signal_id)

            signals.append({
                "id": signal_id,
                "x": float(x),
                "y": float(y),
                "state": traci.trafficlight.getRedYellowGreenState(
                    signal_id
                ),
                "phase": traci.trafficlight.getPhase(signal_id),
            })
        except Exception:
            continue

    # Convert mg/s to g/s. Accumulate emissions over
    # the one-second simulation steps.
    co2_rate_g = co2_rate_mg / 1000.0
    total_co2 += co2_rate_g

    return {
        "status": "running",
        "time": float(traci.simulation.getTime()),
        "vehicle_count": len(vehicles),
        "moving_vehicles": moving,
        "stopped_vehicles": stopped,
        "total_co2": round(total_co2, 4),
        "co2_rate": round(co2_rate_g, 4),
        "waiting_time": round(waiting_time, 2),
        "average_speed": round(
            speed_sum / len(vehicles), 3
        ) if vehicles else 0.0,
        "vehicles": vehicles,
        "signals": signals,
        "error": None,
    }


def run_sumo():
    total_co2 = 0.0
    connection_started = False

    try:
        if not SUMO_CONFIG.is_file():
            raise FileNotFoundError(
                f"SUMO configuration not found: {SUMO_CONFIG}"
            )

        # Set SUMO_BINARY to "sumo-gui" to open the
        # graphical SUMO application instead of headless SUMO.
        binary_name = os.environ.get(
            "SUMO_BINARY", "sumo"
        )
        sumo_binary = sumolib.checkBinary(binary_name)

        update_state(
            status="starting",
            time=0,
            error=None,
            total_co2=0.0,
            vehicles=[],
            signals=[],
            roads=[],
        )

        traci.start([
            sumo_binary,
            "-c", str(SUMO_CONFIG),
            "--step-length", "1",
            "--no-step-log", "true",
        ])
        connection_started = True

        roads = get_roads()
        update_state(roads=roads, status="running")

        sim_time = 0.0

        while not stop_event.is_set() and sim_time < MAX_SIM_TIME:
            traci.simulationStep()
            sim_time = traci.simulation.getTime()

            new_data = collect_simulation_data(total_co2)
            total_co2 = new_data["total_co2"]

            update_state(**new_data, roads=roads)

            # Allow pending vehicles to depart. Stop when
            # all traffic has finished and the simulation
            # has progressed beyond its initial steps.
            if (
                traci.simulation.getMinExpectedNumber() == 0
                and not traci.vehicle.getIDList()
                and sim_time >= 5
            ):
                break

        update_state(
            status="stopped",
            error=None,
        )

    except Exception as exc:
        update_state(
            status="error",
            error=f"{type(exc)._name_}: {exc}",
        )

    finally:
        if connection_started:
            try:
                traci.close()
            except Exception:
                pass

        stop_event.clear()


@app.get("/")
def home():
    return {
        "message": "EcoTwin Urban Carbon Dispersal API is running",
        "docs": "/docs",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "sumo_config_exists": SUMO_CONFIG.is_file(),
        "simulation_status": get_state()["status"],
    }


@app.get("/simulation")
def get_simulation():
    return get_state()


@app.post("/simulation/start")
def start_simulation():
    global simulation_thread

    if simulation_thread is not None and simulation_thread.is_alive():
        return JSONResponse(
            status_code=409,
            content={"detail": "Simulation is already running."},
        )

    stop_event.clear()

    update_state(
        status="starting",
        error=None,
        time=0,
        vehicle_count=0,
        moving_vehicles=0,
        stopped_vehicles=0,
        total_co2=0.0,
        co2_rate=0.0,
        waiting_time=0.0,
        average_speed=0.0,
        vehicles=[],
        signals=[],
        roads=[],
    )

    simulation_thread = threading.Thread(
        target=run_sumo,
        daemon=True,
    )
    simulation_thread.start()

    return {
        "message": "EcoTwin SUMO simulation is starting.",
        "status": "starting",
    }


@app.post("/simulation/stop")
def stop_simulation():
    if simulation_thread is None or not simulation_thread.is_alive():
        return {
            "message": "Simulation is already stopped.",
            "status": get_state()["status"],
        }

    stop_event.set()

    return {
        "message": "Simulation stop requested.",
        "status": "stopping",
    }


@app.post("/simulation/step")
def step_simulation():
    return JSONResponse(
        status_code=409,
        content={
            "detail": (
                "Simulation advances automatically while running. "
                "Use /simulation/start to begin."
            )
        },
    )


@app.post("/simulation/reset")
def reset_simulation():
    if simulation_thread is not None and simulation_thread.is_alive():
        return JSONResponse(
            status_code=409,
            content={
                "detail": "Stop the simulation before resetting."
            },
        )

    update_state(
        status="stopped",
        time=0,
        vehicle_count=0,
        moving_vehicles=0,
        stopped_vehicles=0,
        total_co2=0.0,
        co2_rate=0.0,
        waiting_time=0.0,
        average_speed=0.0,
        vehicles=[],
        signals=[],
        roads=[],
        error=None,
    )

    return {"message": "Simulation state reset.", "status": "stopped"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    global main_loop

    await websocket.accept()
    main_loop = asyncio.get_running_loop()
    clients.add(websocket)

    try:
        await websocket.send_json(get_state())

        while True:
            # Keep the connection alive. The simulation
            # broadcasts state updates independently.
            await websocket.receive_text()

    except WebSocketDisconnect:
        clients.discard(websocket)
    except Exception:
        clients.discard(websocket)