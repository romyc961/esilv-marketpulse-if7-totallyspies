# Cahier des charges initial — MarketPulse

**Équipe IF7 Totally Spies** · **11 décembre 2026** · **Choix des instruments validé**

## Équipe

Romy, Sakti, Emma et Fatima. 

## Question financière

Sur une année, JPMorgan Chase et Eaton ont-elles surperformé ou sous-performé le S&P 500, et à quels moments leurs trajectoires se sont-elles écartées de l’indice ? Le dashboard s’adresse aux étudiants qui souhaitent comparer une banque et un industriel à un indice de marché large.

| Série | Symbole Yahoo Finance | Place ou diffusion | Rôle |
| --- | --- | --- | --- |
| S&P 500 | [`^GSPC`](https://finance.yahoo.com/quote/%5EGSPC/history/) | S&P Dow Jones Indices | Indice de référence |
| JPMorgan Chase | [`JPM`](https://finance.yahoo.com/quote/JPM/history/) | NYSE | Instrument A |
| Eaton | [`ETN`](https://finance.yahoo.com/quote/ETN/history/) | NYSE | Instrument B |

Les deux entreprises font partie du S&P 500 et représentent deux secteurs différents.

## Données et calculs

- Télécharger environ un an de données quotidiennes Yahoo Finance, jusqu’à la dernière séance complète, avec la même fenêtre pour les trois séries. Afficher les dates effectivement utilisées.
- Comparer les cours de clôture ajustés des fractionnements sur les actions et les niveaux de clôture du S&P 500. La comparaison porte sur la performance de prix hors dividendes.
- Trier les dates et conserver les séances avec une valeur valide pour les trois séries. Écarter les jours non cotés et signaler les observations manquantes. Si deux dates communes sont séparées par une séance manquante, le rendement mesure la variation sur tout l’intervalle.
- Calculer les rendements entre observations communes, la performance cumulée, les courbes en base 100 et l’écart de performance cumulée de chaque action face à l’indice, en points de pourcentage.

## Dashboard Dash

Afficher les trois courbes sur un graphique, la performance cumulée de chaque série et les deux écarts face à l’indice. Un sélecteur de période recalcule les indicateurs et ramène la base 100 au premier jour commun de la fenêtre. Afficher les dates, la fréquence et les unités. Prévoir un message si la source est indisponible ou si la fenêtre sélectionnée contient moins de deux dates communes.

## Backlog

| Tâche | Développeur | Reviewer | Issue | PR |
| --- | --- | --- | --- | --- |
| Acquisition des données | Emma | Sakti | Aucune Issue associée | [#1](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/1) |
| Indicateurs financiers | Fatima | Emma (#3), Sakti (#10) | [#2](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/2), [#9](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/9) | [#3](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/3), [#10](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/10) |
| Dashboard Dash | Romy (#5), Fatima (#12) | Sakti (#5), Romy (#12) | [#6](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/6), [#11](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/11) | [#5](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/5), [#12](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/12) |
| Structure du projet | Sakti | Fatima | [#7](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/7) | [#8](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/8) |
| Tests hors ligne et CI | Sakti | Emma | [#15](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/15) | [#13](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/13) |
| Documentation | Sakti | Fatima | [#16](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues/16) | [#14](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/14) |
| Fichier .gitignore | Fatima | Romy | — | [#4](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/pull/4) |

Les Issues liées décrivent les critères d’acceptation des tâches correspondantes.

## Architecture et vérification

- `src/data/` pour l’acquisition, `src/analytics/` pour les calculs et `src/app/` pour Dash.
- `tests/` pour les tests et les données de test hors ligne, `scripts/` pour le lancement et `.github/workflows/` pour la CI.
- Procédure cible sous Linux avec Python 3.12. Créer un environnement virtuel avec `python3 -m venv .venv`, l’activer avec `source .venv/bin/activate`, puis installer les dépendances avec `python -m pip install -r requirements.txt`. Le lancement se fait avec `bash scripts/run_dashboard.sh`. Vérifications prévues avec `ruff check .`, `ruff format --check .` et `pytest -q`.
- Principaux risques à traiter. Indisponibilité de Yahoo Finance, données manquantes et différences de calendrier. Les jeux de données de test seront identifiés comme tels. Le périmètre initial couvre l’exécution locale et la CI GitHub Actions.
