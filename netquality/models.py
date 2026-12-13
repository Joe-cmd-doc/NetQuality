"""Classes de dades del projecte NetQuality."""
from dataclasses import dataclass, field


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


@dataclass
class Llindars:
    """Límits de cada indicador: per sota del primer és correcte,
    fins al segon (inclòs) és degradat i per sobre és crític."""
    rtt_correcte: float = 150.0
    rtt_degradat: float = 300.0
    jitter_correcte: float = 30.0
    jitter_degradat: float = 60.0
    perdua_correcta: float = 1.0
    perdua_degradada: float = 5.0


@dataclass
class ResultatAnalisi:
    """Resultat de l'anàlisi d'un conjunt de mostres."""
    desti: str
    enviats: int
    rebuts: int
    latencia: float | None
    jitter: float | None
    perdua: float | None
    estat: str
    motius: list[str] = field(default_factory=list)