"""Punt d'entrada: python -m netquality.main fitxer.csv"""
import argparse
import sys

from netquality.diagnostic import analitzar
from netquality.informe import text_informe, desar_json
from netquality.lectura import llegir_csv, ErrorFitxer


def crear_parser():
    p = argparse.ArgumentParser(
        description="NetQuality: analitzador de qualitat de xarxa")
    p.add_argument("fitxer", help="fitxer CSV amb les mesures")
    p.add_argument("--json", metavar="SORTIDA",
                   help="desa l'informe en un fitxer JSON")
    return p


def main(arguments=None):
    args = crear_parser().parse_args(arguments)
    try:
        mostres, errors = llegir_csv(args.fitxer)
    except ErrorFitxer as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    if not mostres:
        print("Error: el fitxer no conté cap mesura vàlida.", file=sys.stderr)
        return 1

    resultat = analitzar(mostres)
    print(text_informe(resultat, errors))
    if args.json:
        desar_json(resultat, args.json)
        print(f"Informe desat a {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())