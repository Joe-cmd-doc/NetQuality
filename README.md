# NetQuality

Analitzador de qualitat de xarxa en Python. A partir de mesures guardades en un fitxer CSV, calcula la latència mitjana, el jitter i el percentatge de paquets perduts, i classifica l'estat de la connexió com a correcte, degradat o crític.

Projecte final de Fonaments d'Enginyeria de Software (UAB, curs 2026–2027).

## Estat

Versió beta: el flux principal funciona (lectura i validació del CSV, càlcul de mètriques, diagnòstic i informe). Pendent: conversor de la sortida de *ping* a CSV.

## Requisits

- Python 3.10 o superior
- Dependències (només per executar les proves): `pip install -r requirements.txt`

## Format del CSV

Una fila per paquet enviat. El RTT és en mil·lisegons i queda buit si el paquet s'ha perdut.

```
timestamp,desti,seq,rtt_ms
2026-12-01 10:00:00,8.8.8.8,1,23.4
2026-12-01 10:00:02,8.8.8.8,3,
```

## Ús

Des de la carpeta arrel del repositori:

```
python -m netquality.main data/exemple_perdues.csv
```

Resultat:

```
Anàlisi de 8.8.8.8 (10 paquets enviats, 8 rebuts)
Latència mitjana: 34,0 ms
Jitter: 4,0 ms
Pèrdua de paquets: 20,0 %
Estat: CRÍTIC (pèrdua de paquets)
```

Les files incorrectes del CSV s'ignoren i es llisten al final de l'informe. Si el fitxer no existeix, està buit o li falten columnes, el programa mostra un missatge d'error.

### Opcions

- `--json SORTIDA`: desa també l'informe en un fitxer JSON.
- `--rtt CORRECTE DEGRADAT`, `--jitter CORRECTE DEGRADAT`, `--perdua CORRECTE DEGRADAT`: canvien els llindars. Cada opció rep dos valors: fins on és correcte i fins on és degradat; per sobre del segon, l'estat és crític.

Exemples:

```
python -m netquality.main data/exemple_correcte.csv --json informe.json
python -m netquality.main data/exemple_correcte.csv --rtt 10 50
```

### Llindars per defecte

| Indicador | Correcte | Degradat | Crític |
|---|---|---|---|
| Latència (RTT mitjà) | < 150 ms | 150–300 ms | > 300 ms |
| Jitter | < 30 ms | 30–60 ms | > 60 ms |
| Pèrdua de paquets | < 1 % | 1–5 % | > 5 % |

L'estat global és el pitjor dels tres indicadors. Són valors orientatius per a comunicacions en temps real.

## Estructura

- `netquality/`: codi del programa (lectura, mètriques, diagnòstic, informe i conversor de *ping*, aquest últim pendent)
- `tests/`: proves automàtiques
- `data/`: fitxers CSV d'exemple

## Proves

```
pip install -r requirements.txt
python -m pytest
```