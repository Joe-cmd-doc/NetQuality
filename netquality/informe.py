"""Informe per terminal i desament en JSON."""
import json
from dataclasses import asdict


def _num(valor, unitat):
    if valor is None:
        return "no disponible"
    return f"{valor:.1f} {unitat}".replace(".", ",")


def text_informe(resultat, errors=None):
    """Retorna el text de l'informe (no l'imprimeix)."""
    linies = [
        f"Anàlisi de {resultat.desti} ({resultat.enviats} paquets enviats, "
        f"{resultat.rebuts} rebuts)",
        f"Latència mitjana: {_num(resultat.latencia, 'ms')}",
        f"Jitter: {_num(resultat.jitter, 'ms')}",
        f"Pèrdua de paquets: {_num(resultat.perdua, '%')}",
    ]
    estat = f"Estat: {resultat.estat}"
    if resultat.motius:
        estat += " (" + ", ".join(resultat.motius) + ")"
    linies.append(estat)
    if errors:
        linies.append(f"Files ignorades per errors: {len(errors)}")
        linies.extend(f"  {e}" for e in errors)
    return "\n".join(linies)


def desar_json(resultat, ruta):
    """Desa el resultat de l'anàlisi en un fitxer JSON."""
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(asdict(resultat), f, ensure_ascii=False, indent=2)