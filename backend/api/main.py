import asyncio
import math
import random
import threading
import time

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="EcoTwin MVP - Traffic & Carbon",
    version="1.0.0"
)


# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# GLOBAL SIMULATION STATE
# ---------------------------------------------------------

lock = threading.Lock()

running = True
step = 0
sim_time = 0.0

vehicles = []


# ---------------------------------------------------------
# 3 x 3 CITY GRID
# ---------------------------------------------------------

JUNCTIONS = [
    (20, 20),
    (50, 20),
    (80, 20),

    (20, 50),
    (50, 50),
    (80, 50),

    (20, 80),
    (50, 80),
    (80, 80),
]


# ---------------------------------------------------------
# VEHICLE ROUTES
# ---------------------------------------------------------

PATHS = [
    [(2, 20), (98, 20)],
    [(2, 50), (98, 50)],
    [(2, 80), (98, 80)],

    [(20, 2), (20, 98)],
    [(50, 2), (50, 98)],
    [(80, 2), (80, 98)],

    [(2, 20), (98, 20), (98, 50), (2, 50)],
    [(80, 80), (80, 2), (50, 2), (50, 80)],
]


# ---------------------------------------------------------
# CREATE VEHICLE
# ---------------------------------------------------------

def make_vehicle(index):

    path = PATHS[index % len(PATHS)]

    horizontal = (
        abs(path[0][1] - path[-1][1])
        <
        abs(path[0][0] - path[-1][0])
    )

    return {
        "id": f"V{index + 1}",
        "x": random.uniform(0, 100),
        "y": path[0][1] if horizontal else random.uniform(0, 100),
        "speed": random.uniform(0.35, 0.75),
        "route": index % len(PATHS),
        "horizontal": horizontal,
        "dir": 1 if index % 2 == 0 else -1,
        "stopped": False,
    }


# ---------------------------------------------------------
# RESET SIMULATION
# ---------------------------------------------------------

def reset_state():

    global vehicles
    global step
    global sim_time
    global running

    with lock:

        random.seed(7)

        vehicles = [
            make_vehicle(i)
            for i in range(23)
        ]

        for i, vehicle in enumerate(vehicles):

            if i % 3 == 0:

                vehicle["horizontal"] = False

                vehicle["x"] = PATHS[
                    i % len(PATHS)
                ][0][0]

                vehicle["y"] = random.uniform(0, 100)

        step = 0

        sim_time = 0.0

        running = True


reset_state()


# ---------------------------------------------------------
# TRAFFIC LIGHTS
# ---------------------------------------------------------

def traffic_lights():

    states = []

    phase = step % 24

    for index in range(9):

        current = (
            phase + index * 3
        ) % 24

        if current < 11:
            state = "green"

        elif current < 14:
            state = "yellow"

        else:
            state = "red"

        states.append(
            {
                "id": index,
                "state": state,
            }
        )

    return states


# ---------------------------------------------------------
# CREATE CURRENT SIMULATION SNAPSHOT
# ---------------------------------------------------------

def snapshot():

    with lock:

        moving = sum(
            1
            for vehicle in vehicles
            if not vehicle["stopped"]
        )

        stopped = (
            len(vehicles) - moving
        )

        total_co2 = (
            92.0
            + step * 1.65
            + stopped * 0.9
        )

        waiting = (
            18.0
            + stopped * 3.8
            + (step % 17) * 0.45
        )

        hotspot = min(
            99.0,
            18.0
            + stopped * 2.1
            + 11.0 * (
                0.5
                + 0.5 * math.sin(step / 7)
            )
        )

        return {

            "status": (
                "running"
                if running
                else "stopped"
            ),

            "step": step,

            "time": round(
                sim_time,
                1
            ),

            "vehicle_count": len(
                vehicles
            ),

            "moving_vehicles": moving,

            "stopped_vehicles": stopped,

            "total_co2": round(
                total_co2,
                2
            ),

            "waiting_time": round(
                waiting,
                1
            ),

            "hotspot_level": round(
                hotspot,
                1
            ),

            "vehicles": [

                {
                    "id": vehicle["id"],

                    "x": round(
                        vehicle["x"],
                        2
                    ),

                    "y": round(
                        vehicle["y"],
                        2
                    ),

                    "stopped": vehicle["stopped"],

                    "route": vehicle["route"],
                }

                for vehicle in vehicles
            ],

            "traffic_lights":
                traffic_lights(),
        }


# ---------------------------------------------------------
# SIMULATION LOOP
# ---------------------------------------------------------

def simulation_loop():

    global step
    global sim_time

    while True:

        time.sleep(0.25)

        with lock:

            if not running:
                continue

            step += 1

            sim_time += 0.25

            current_lights = traffic_lights()

            for index, vehicle in enumerate(
                vehicles
            ):

                near_junction = any(

                    abs(
                        vehicle["x"] - junction_x
                    ) < 2.2

                    and

                    abs(
                        vehicle["y"] - junction_y
                    ) < 2.2

                    for junction_x, junction_y
                    in JUNCTIONS
                )

                light = current_lights[
                    vehicle["route"] % 9
                ]["state"]

                vehicle["stopped"] = (
                    near_junction
                    and light == "red"
                    and index % 2 == 0
                )

                if vehicle["stopped"]:
                    continue

                if vehicle["horizontal"]:

                    vehicle["x"] += (
                        vehicle["speed"]
                        * vehicle["dir"]
                    )

                    if vehicle["x"] > 102:
                        vehicle["x"] = -2

                    if vehicle["x"] < -2:
                        vehicle["x"] = 102

                    vehicle["y"] = PATHS[
                        vehicle["route"]
                    ][0][1]

                else:

                    vehicle["y"] += (
                        vehicle["speed"]
                        * vehicle["dir"]
                    )

                    if vehicle["y"] > 102:
                        vehicle["y"] = -2

                    if vehicle["y"] < -2:
                        vehicle["y"] = 102

                    vehicle["x"] = PATHS[
                        vehicle["route"]
                    ][0][0]


threading.Thread(
    target=simulation_loop,
    daemon=True
).start()


# ---------------------------------------------------------
# BASIC API
# ---------------------------------------------------------

@app.get("/")
def root():

    return {
        "name": "EcoTwin MVP - Traffic & Carbon",
        "status": "ok",
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "ecotwin-backend",
    }


@app.get("/simulation")
def get_simulation():

    return snapshot()


# ---------------------------------------------------------
# START
# ---------------------------------------------------------

@app.post("/simulation/start")
def start_simulation():

    global running

    with lock:
        running = True

    return snapshot()


# ---------------------------------------------------------
# STOP
# ---------------------------------------------------------

@app.post("/simulation/stop")
def stop_simulation():

    global running

    with lock:
        running = False

    return snapshot()


# ---------------------------------------------------------
# RESET
# ---------------------------------------------------------

@app.post("/simulation/reset")
def reset_simulation():

    reset_state()

    return snapshot()


# ---------------------------------------------------------
# MANUAL STEP
# ---------------------------------------------------------

@app.post("/simulation/step")
def step_simulation():

    global step
    global sim_time

    with lock:

        step += 1

        sim_time += 0.25

    return snapshot()


# ---------------------------------------------------------
# WEBSOCKET
# ---------------------------------------------------------

@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    try:

        while True:

            await websocket.send_json(
                snapshot()
            )

            await asyncio.sleep(0.25)

    except WebSocketDisconnect:

        pass