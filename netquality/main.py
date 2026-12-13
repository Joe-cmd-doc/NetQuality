"""Punt d'entrada: python -m netquality.main fitxer.csv"""
import argparse
import sys

from netquality.diagnostic import analitzar
from netquality.informe import text_informe, desar_json
from netquality.lectura import llegir_csv, ErrorFitxer
from netquality.models import Llindars


def crear_parser():
    defecte = Llindars()
    p = argparse.ArgumentParser(
        description="NetQuality: analitzador de qualitat de xarxa")
    p.add_argument("fitxer", help="fitxer CSV amb les mesures")
    p.add_argument("--json", metavar="SORTIDA",
                   help="desa l'informe en un fitxer JSON")

    llindars = p.add_argument_group(
        "llindars (opcional)",
        "Cada opció rep dos valors: fins on és correcte i fins on és "
        "degradat. Per sobre del segon, l'estat és crític.")
    llindars.add_argument(
        "--rtt", nargs=2, type=float, metavar=("CORRECTE", "DEGRADAT"),
        default=[defecte.rtt_correcte, defecte.rtt_degradat],
        help="llindars de latència en ms (per defecte: %(default)s)")
    llindars.add_argument(
        "--jitter", nargs=2, type=float, metavar=("CORRECTE", "DEGRADAT"),
        default=[defecte.jitter_correcte, defecte.jitter_degradat],
        help="llindars de jitter en ms (per defecte: %(default)s)")
    llindars.add_argument(
        "--perdua", nargs=2, type=float, metavar=("CORRECTE", "DEGRADAT"),
        default=[defecte.perdua_correcta, defecte.perdua_degradada],
        help="llindars de pèrdua en %% (per defecte: %(default)s)")
    return p


def crear_llindars(args):
    """Construeix els Llindars a partir dels arguments.

    Llança ValueError si algun parell no és vàlid.
    """
    for nom, (correcte, degradat) in [("--rtt", args.rtt),
                                       ("--jitter", args.jitter),
                                       ("--perdua", args.perdua)]:
        if correcte < 0 or degradat < correcte:
            raise ValueError(
                f"{nom}: cal 0 <= CORRECTE <= DEGRADAT "
                f"(s'ha rebut {correcte} i {degradat})")
    return Llindars(
        rtt_correcte=args.rtt[0], rtt_degradat=args.rtt[1],
        jitter_correcte=args.jitter[0], jitter_degradat=args.jitter[1],
        perdua_correcta=args.perdua[0], perdua_degradada=args.perdua[1])


def main(arguments=None):
    args = crear_parser().parse_args(arguments)
    try:
        llindars = crear_llindars(args)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    try:
        mostres, errors = llegir_csv(args.fitxer)
    except ErrorFitxer as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    if not mostres:
        print("Error: el fitxer no conté cap mesura vàlida.", file=sys.stderr)
        return 1

    resultat = analitzar(mostres, llindars)
    print(text_informe(resultat, errors))
    if args.json:
        desar_json(resultat, args.json)
        print(f"Informe desat a {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())