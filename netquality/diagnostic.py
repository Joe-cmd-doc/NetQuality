"""Diagnòstic de l'estat de la connexió a partir de les mètriques."""
from netquality.metriques import latencia_mitjana, jitter, percentatge_perdua
from netquality.models import Llindars, ResultatAnalisi

CORRECTE = "CORRECTE"
DEGRADAT = "DEGRADAT"
CRITIC = "CRÍTIC"
_GRAVETAT = {CORRECTE: 0, DEGRADAT: 1, CRITIC: 2}


def classificar(valor, llindar_correcte, llindar_degradat):
    """Retorna l'estat d'un sol indicador."""
    if valor < llindar_correcte:
        return CORRECTE
    if valor <= llindar_degradat:
        return DEGRADAT
    return CRITIC


def analitzar(mostres, llindars=None):
    """Calcula les mètriques i l'estat global. Retorna un ResultatAnalisi."""
    if not mostres:
        raise ValueError("No hi ha mostres per analitzar.")
    if llindars is None:
        llindars = Llindars()

    lat = latencia_mitjana(mostres)
    jit = jitter(mostres)
    per = percentatge_perdua(mostres)

    indicadors = [
        ("latència", lat, llindars.rtt_correcte, llindars.rtt_degradat),
        ("jitter", jit, llindars.jitter_correcte, llindars.jitter_degradat),
        ("pèrdua de paquets", per,
         llindars.perdua_correcta, llindars.perdua_degradada),
    ]

    estats = []
    for nom, valor, correcte, degradat in indicadors:
        if valor is not None:  # no es pot classificar el que no es pot calcular
            estats.append((nom, classificar(valor, correcte, degradat)))

    estat = CORRECTE
    for _, e in estats:
        if _GRAVETAT[e] > _GRAVETAT[estat]:
            estat = e

    # Els motius són els indicadors que arriben al pitjor estat
    motius = []
    if estat != CORRECTE:
        motius = [nom for nom, e in estats if e == estat]

    rebuts = sum(1 for m in mostres if not m.perduda)
    return ResultatAnalisi(
        desti=mostres[0].desti,
        enviats=len(mostres),
        rebuts=rebuts,
        latencia=lat,
        jitter=jit,
        perdua=per,
        estat=estat,
        motius=motius,
    )