from fastapi import APIRouter, WebSocket

from backend.services.state_broadcaster import (
    broadcaster
)

from backend.services.simulation_service import (
    simulation_service
)


router = APIRouter()


@router.websocket("/ws/simulation")
async def simulation_websocket(
    websocket: WebSocket
):

    await broadcaster.connect(
        websocket
    )

    try:

        while True:

            data = await websocket.receive_text()

            if data == "start":

                simulation_service.start()

                await broadcaster.broadcast(
                    {
                        "type": "simulation_started"
                    }
                )

            elif data == "step":

                state = (
                    simulation_service.step()
                )

                await broadcaster.broadcast(
                    {
                        "type": "simulation_state",
                        "data": state
                    }
                )

            elif data == "state":

                state = (
                    simulation_service.get_state()
                )

                await broadcaster.broadcast(
                    {
                        "type": "simulation_state",
                        "data": state
                    }
                )

            elif data == "stop":

                result = (
                    simulation_service.stop()
                )

                await broadcaster.broadcast(
                    {
                        "type": "simulation_stopped",
                        "data": result
                    }
                )

    except Exception:

        broadcaster.disconnect(
            websocket
        )