import pytest

from netquality.diagnostic import (analitzar, classificar,
                                   CORRECTE, DEGRADAT, CRITIC)
from netquality.lectura import llegir_csv
from netquality.models import Mostra, Llindars


def crear_mostres(*rtts):
    return [Mostra(seq=i + 1, timestamp="", desti="8.8.8.8", rtt_ms=r)
            for i, r in enumerate(rtts)]


def test_classificar_limits():
    assert classificar(149.9, 150, 300) == CORRECTE
    assert classificar(150, 150, 300) == DEGRADAT
    assert classificar(300, 150, 300) == DEGRADAT
    assert classificar(300.1, 150, 300) == CRITIC


def test_connexio_correcta():
    r = analitzar(crear_mostres(20, 22, 21))
    assert r.estat == CORRECTE
    assert r.motius == []


def test_latencia_degradada():
    r = analitzar(crear_mostres(200, 200, 200))
    assert r.estat == DEGRADAT
    assert r.motius == ["latència"]


def test_perdua_critica():
    r = analitzar(crear_mostres(20, None, 20, 20))
    assert r.estat == CRITIC
    assert r.motius == ["pèrdua de paquets"]


def test_pitjor_indicador_mana():
    # latència degradada, però pèrdua crítica: l'estat global és crític
    r = analitzar(crear_mostres(200, None, 200, 200))
    assert r.estat == CRITIC
    assert r.motius == ["pèrdua de paquets"]


def test_cap_paquet_rebut():
    r = analitzar(crear_mostres(None, None))
    assert r.estat == CRITIC
    assert r.latencia is None


def test_llindars_personalitzats():
    llindars = Llindars(rtt_correcte=10, rtt_degradat=50)
    r = analitzar(crear_mostres(20, 20, 20), llindars)
    assert r.estat == DEGRADAT


def test_sense_mostres():
    with pytest.raises(ValueError):
        analitzar([])


def test_exemples_csv():
    mostres, _ = llegir_csv("data/exemple_correcte.csv")
    assert analitzar(mostres).estat == CORRECTE

    mostres, _ = llegir_csv("data/exemple_perdues.csv")
    r = analitzar(mostres)
    assert r.estat == CRITIC
    assert (r.enviats, r.rebuts) == (10, 8)