import pytest

from netquality.lectura import llegir_csv
from netquality.metriques import latencia_mitjana, jitter, percentatge_perdua
from netquality.models import Mostra


def crear_mostres(*rtts):
    """Crea mostres a partir d'una llista de RTT (None = perdut)."""
    return [Mostra(seq=i + 1, timestamp="", desti="8.8.8.8", rtt_ms=r)
            for i, r in enumerate(rtts)]


def test_latencia_mitjana():
    assert latencia_mitjana(crear_mostres(20, 30, 25)) == pytest.approx(25)


def test_jitter():
    assert jitter(crear_mostres(20, 30, 25)) == pytest.approx(7.5)


def test_percentatge_perdua():
    assert percentatge_perdua(crear_mostres(10, None, 20, 30)) == pytest.approx(25)


def test_jitter_ignora_paquets_perduts():
    # Els RTT rebuts són 20, 30, 25: el mateix resultat que sense pèrdua
    assert jitter(crear_mostres(20, None, 30, 25)) == pytest.approx(7.5)


def test_cap_paquet_rebut():
    mostres = crear_mostres(None, None)
    assert latencia_mitjana(mostres) is None
    assert jitter(mostres) is None
    assert percentatge_perdua(mostres) == pytest.approx(100)


def test_un_sol_paquet_rebut():
    mostres = crear_mostres(20, None)
    assert latencia_mitjana(mostres) == pytest.approx(20)
    assert jitter(mostres) is None


def test_llista_buida():
    assert percentatge_perdua([]) is None


def test_exemple_correcte():
    mostres, _ = llegir_csv("data/exemple_correcte.csv")
    assert latencia_mitjana(mostres) == pytest.approx(22.2)
    assert jitter(mostres) == pytest.approx(2.0)
    assert percentatge_perdua(mostres) == pytest.approx(0)


def test_exemple_perdues():
    mostres, _ = llegir_csv("data/exemple_perdues.csv")
    assert latencia_mitjana(mostres) == pytest.approx(34.0)
    assert jitter(mostres) == pytest.approx(4.0)
    assert percentatge_perdua(mostres) == pytest.approx(20)