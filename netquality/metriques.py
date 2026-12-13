"""Càlcul de les mètriques de qualitat de xarxa."""


def _rtts_rebuts(mostres):
    """Llista dels RTT dels paquets que han arribat."""
    return [m.rtt_ms for m in mostres if not m.perduda]


def latencia_mitjana(mostres):
    """Mitjana dels RTT rebuts, o None si no se n'ha rebut cap."""
    rtts = _rtts_rebuts(mostres)
    if not rtts:
        return None
    return sum(rtts) / len(rtts)


def jitter(mostres):
    """Mitjana de les diferències absolutes entre RTT rebuts consecutius.

    Retorna None si hi ha menys de dos paquets rebuts.
    """
    rtts = _rtts_rebuts(mostres)
    if len(rtts) < 2:
        return None
    diferencies = [abs(rtts[i] - rtts[i - 1]) for i in range(1, len(rtts))]
    return sum(diferencies) / len(diferencies)


def percentatge_perdua(mostres):
    """Percentatge de paquets perduts, o None si no hi ha mostres."""
    if not mostres:
        return None
    perdudes = sum(1 for m in mostres if m.perduda)
    return perdudes / len(mostres) * 100