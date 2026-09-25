"""
State broadcasting service for the EcoTwin RL Urban Carbon Dispersal project.
"""

from typing import Any, Dict, List


class StateBroadcaster:
    """Manages subscribers and broadcasts simulation states."""

    def _init_(self) -> None:
        self._subscribers: List[Any] = []

    def subscribe(self, subscriber: Any) -> None:
        """Add a subscriber if it is not already registered."""
        if subscriber not in self._subscribers:
            self._subscribers.append(subscriber)

    def unsubscribe(self, subscriber: Any) -> None:
        """Remove a subscriber."""
        if subscriber in self._subscribers:
            self._subscribers.remove(subscriber)

    async def broadcast(self, state: Dict[str, Any]) -> None:
        """Send a state update to all subscribers."""
        disconnected = []

        for subscriber in self._subscribers:
            try:
                await subscriber.send_json(
                    {
                        "type": "state",
                        "data": state,
                    }
                )
            except Exception:
                disconnected.append(subscriber)

        for subscriber in disconnected:
            self.unsubscribe(subscriber)

    @property
    def subscriber_count(self) -> int:
        """Return the number of active subscribers."""
        return len(self._subscribers)


state_broadcaster = StateBroadcaster()