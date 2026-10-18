from fastapi import APIRouter

from backend.services.simulation_service import (
    simulation_service
)

from backend.services.ppo_service import (
    ppo_service
)


router = APIRouter(
    prefix="/api/simulation",
    tags=["Simulation"]
)


@router.post("/start")
def start_simulation():

    return simulation_service.start()


@router.post("/step")
def simulation_step():

    return simulation_service.step()


@router.get("/state")
def simulation_state():

    return simulation_service.get_state()


@router.post("/stop")
def stop_simulation():

    return simulation_service.stop()


@router.post("/ppo/train")
def train_ppo():

    return ppo_service.train()


@router.post("/ppo/evaluate")
def evaluate_ppo():

    return ppo_service.evaluate()