# MarketPulse — IF7 Totally Spies

Projet final ESILV réalisé par Romy, Sakti, Emma et Fatima.

MarketPulse compare deux instruments financiers à un indice de référence
sur une période commune et présente les résultats dans un dashboard Dash.


[Cahier des charges initial](docs/PROJECT_SCOPE.md)

## Périmètre
Indice : S&P 500. Instruments : JPMorgan Chase (JPM) et Eaton (ETN).
Source : Yahoo Finance, clôtures quotidiennes sur un an, hors dividendes.

## Installation (Linux, Python 3.12)
```bash
git clone https://github.com/romyc961/esilv-marketpulse-if7-totallyspies.git
cd esilv-marketpulse-if7-totallyspies
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancement
```bash
bash scripts/run_dashboard.sh
```
Ouvrir ensuite http://127.0.0.1:8050.

## Vérifications
```bash
bash scripts/check.sh
```

## Limites connues
- Le dashboard nécessite un accès à Yahoo Finance (pas les tests).
- Les données sont chargées une fois par démarrage du serveur.
- La dernière séance peut être incomplète si le marché est ouvert.
