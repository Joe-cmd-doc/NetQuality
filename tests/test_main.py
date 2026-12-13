from netquality.main import main


def test_llindars_per_defecte(capsys):
    assert main(["data/exemple_correcte.csv"]) == 0
    assert "Estat: CORRECTE" in capsys.readouterr().out


def test_llindars_personalitzats(capsys):
    # Amb un llindar de latència molt baix, la mateixa mesura passa a degradada
    assert main(["data/exemple_correcte.csv", "--rtt", "10", "50"]) == 0
    assert "Estat: DEGRADAT (latència)" in capsys.readouterr().out


def test_llindars_invalids(capsys):
    assert main(["data/exemple_correcte.csv", "--rtt", "300", "100"]) == 1
    assert "Error" in capsys.readouterr().err


def test_fitxer_inexistent(capsys):
    assert main(["data/no_existeix.csv"]) == 1
    assert "No s'ha trobat" in capsys.readouterr().err