import json

from netquality.diagnostic import analitzar
from netquality.informe import text_informe, desar_json
from netquality.lectura import llegir_csv


def test_text_informe_perdues():
    mostres, errors = llegir_csv("data/exemple_perdues.csv")
    text = text_informe(analitzar(mostres), errors)
    assert "Latència mitjana: 34,0 ms" in text
    assert "Pèrdua de paquets: 20,0 %" in text
    assert "Estat: CRÍTIC (pèrdua de paquets)" in text


def test_desar_json(tmp_path):
    mostres, _ = llegir_csv("data/exemple_correcte.csv")
    ruta = tmp_path / "informe.json"
    desar_json(analitzar(mostres), ruta)
    dades = json.loads(ruta.read_text(encoding="utf-8"))
    assert dades["estat"] == "CORRECTE"
    assert dades["enviats"] == 10