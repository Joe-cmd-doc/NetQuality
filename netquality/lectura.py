"""Lectura i validació del fitxer CSV de mesures."""
import csv
import math

from netquality.models import Mostra

COLUMNES = ["timestamp", "desti", "seq", "rtt_ms"]


class ErrorFitxer(Exception):
    """Error que impedeix llegir el fitxer sencer."""


def llegir_csv(ruta):
    """Llegeix el CSV i retorna (mostres, errors).

    Les files incorrectes no aturen la lectura: s'ignoren i es
    guarda un missatge a la llista d'errors. Els problemes que
    afecten tot el fitxer (no existeix, buit, sense columnes)
    llancen ErrorFitxer.
    """
    mostres = []
    errors = []
    try:
        with open(ruta, newline="", encoding="utf-8-sig") as f:
            lector = csv.DictReader(f)
            if lector.fieldnames is None:
                raise ErrorFitxer("El fitxer està buit.")
            absents = [c for c in COLUMNES if c not in lector.fieldnames]
            if absents:
                raise ErrorFitxer("Falten columnes: " + ", ".join(absents))
            for fila in lector:
                try:
                    mostres.append(_fila_a_mostra(fila))
                except ValueError as e:
                    errors.append(f"Línia {lector.line_num}: {e}")
    except FileNotFoundError:
        raise ErrorFitxer(f"No s'ha trobat el fitxer: {ruta}")
    return mostres, errors


def _fila_a_mostra(fila):
    """Converteix una fila del CSV en una Mostra o llança ValueError."""
    if any(fila[c] is None for c in COLUMNES):
        raise ValueError("fila incompleta")

    try:
        seq = int(fila["seq"])
    except ValueError:
        raise ValueError(f"seq no és un enter: {fila['seq']!r}")
    if seq < 0:
        raise ValueError("seq negatiu")

    text_rtt = fila["rtt_ms"].strip()
    if text_rtt == "":
        rtt = None  # paquet perdut
    else:
        try:
            rtt = float(text_rtt)
        except ValueError:
            raise ValueError(f"rtt_ms no és un número: {text_rtt!r}")
        if not math.isfinite(rtt) or rtt < 0:
            raise ValueError(f"rtt_ms no vàlid: {text_rtt!r}")

    return Mostra(seq=seq, timestamp=fila["timestamp"],
                  desti=fila["desti"], rtt_ms=rtt)