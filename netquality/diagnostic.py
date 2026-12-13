"""Diagnòstic de l'estat de la connexió a partir de les mètriques."""
from netquality.metriques import latencia_mitjana, jitter, percentatge_perdua
from netquality.models import Llindars, ResultatAnalisi

CORRECTE = "CORRECTE"
DEGRADAT = "DEGRADAT"
CRITIC = "CRÍTIC"

# Els estats ordenats de millor a pitjor
ORDRE_ESTATS = [CORRECTE, DEGRADAT, CRITIC]


def classificar(valor, llindar_correcte, llindar_degradat):
    """Retorna l'estat d'un sol indicador."""
    if valor < llindar_correcte:
        return CORRECTE
    if valor <= llindar_degradat:
        return DEGRADAT
    return CRITIC


def classificar_indicadors(latencia, jitter_ms, perdua, llindars):
    """Classifica cada indicador. Retorna parelles (nom, estat).

    Els indicadors que no s'han pogut calcular (None) s'ometen.
    """
    indicadors = [
        ("latència", latencia,
         llindars.rtt_correcte, llindars.rtt_degradat),
        ("jitter", jitter_ms,
         llindars.jitter_correcte, llindars.jitter_degradat),
        ("pèrdua de paquets", perdua,
         llindars.perdua_correcta, llindars.perdua_degradada),
    ]
    estats = []
    for nom, valor, llindar_correcte, llindar_degradat in indicadors:
        if valor is not None:
            estats.append((nom, classificar(valor, llindar_correcte,
                                            llindar_degradat)))
    return estats


def estat_global(estats):
    """Retorna el pitjor estat de la llista (CORRECTE si està buida)."""
    pitjor = CORRECTE
    for _, estat in estats:
        if ORDRE_ESTATS.index(estat) > ORDRE_ESTATS.index(pitjor):
            pitjor = estat
    return pitjor


def analitzar(mostres, llindars=None):
    """Calcula les mètriques i l'estat global. Retorna un ResultatAnalisi."""
    if not mostres:
        raise ValueError("No hi ha mostres per analitzar.")
    if llindars is None:
        llindars = Llindars()

    latencia = latencia_mitjana(mostres)
    jitter_ms = jitter(mostres)
    perdua = percentatge_perdua(mostres)

    estats = classificar_indicadors(latencia, jitter_ms, perdua, llindars)
    estat = estat_global(estats)

    # Els motius són els indicadors que arriben al pitjor estat
    motius = []
    if estat != CORRECTE:
        motius = [nom for nom, e in estats if e == estat]

    return ResultatAnalisi(
        desti=mostres[0].desti,
        enviats=len(mostres),
        rebuts=sum(1 for m in mostres if not m.perduda),
        latencia=latencia,
        jitter=jitter_ms,
        perdua=perdua,
        estat=estat,
        motius=motius,
    )