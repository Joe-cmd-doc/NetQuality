"""Classes de dades del projecte NetQuality."""
from dataclasses import dataclass


@dataclass
class Mostra:
    """Un paquet enviat. rtt_ms és None si el paquet s'ha perdut."""
    seq: int
    timestamp: str
    desti: str
    rtt_ms: float | None = None

    @property
    def perduda(self) -> bool:
        return self.rtt_ms is None