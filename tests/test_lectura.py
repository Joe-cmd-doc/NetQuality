import pytest

from netquality.lectura import llegir_csv, ErrorFitxer


def test_csv_correcte():
    mostres, errors = llegir_csv("data/exemple_correcte.csv")
    assert len(mostres) == 10
    assert errors == []


def test_csv_amb_perdues():
    mostres, errors = llegir_csv("data/exemple_perdues.csv")
    assert len(mostres) == 10
    assert sum(m.perduda for m in mostres) == 2


def test_csv_erroni():
    mostres, errors = llegir_csv("data/exemple_erroni.csv")
    assert len(mostres) == 2
    assert len(errors) == 3


def test_fitxer_inexistent():
    with pytest.raises(ErrorFitxer):
        llegir_csv("data/no_existeix.csv")


def test_fitxer_buit(tmp_path):
    f = tmp_path / "buit.csv"
    f.write_text("")
    with pytest.raises(ErrorFitxer):
        llegir_csv(str(f))


def test_columna_absent(tmp_path):
    f = tmp_path / "sense_rtt.csv"
    f.write_text("timestamp,desti,seq\n2026-12-07 10:00:00,8.8.8.8,1\n")
    with pytest.raises(ErrorFitxer):
        llegir_csv(str(f))