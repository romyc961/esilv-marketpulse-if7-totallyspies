# Cahier des charges initial — MarketPulse

**Équipe IF7 Totally Spies** · **11 décembre 2026** · **Proposition à valider**

## Équipe

Romy, Sakti, Emma et Fatima. Romy a créé le [dépôt GitHub](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies). L’équipe doit désigner son référent et attribuer les rôles par ticket. L’intervenant doit valider l’univers financier avant le développement.

## Question financière

Sur une année, AMD et NVIDIA ont-elles surperformé ou sous-performé le Nasdaq Composite, et à quels moments leurs trajectoires se sont-elles écartées de l’indice ? Le dashboard s’adresse aux étudiants qui souhaitent comparer deux entreprises de semi-conducteurs à un indice de marché plus large.

| Série | Symbole Yahoo Finance | Place ou diffusion | Rôle |
| --- | --- | --- | --- |
| Nasdaq Composite | [`^IXIC`](https://finance.yahoo.com/quote/%5EIXIC/history/) | Nasdaq GIDS | Indice de référence |
| Advanced Micro Devices | [`AMD`](https://finance.yahoo.com/quote/AMD/history/) | Nasdaq | Instrument A |
| NVIDIA | [`NVDA`](https://finance.yahoo.com/quote/NVDA/history/) | Nasdaq | Instrument B |

Les deux actions sont cotées au Nasdaq et opèrent dans les semi-conducteurs. La disponibilité des trois séries sur toute la fenêtre sera contrôlée à l’acquisition.

## Données et calculs

- Télécharger environ un an de données quotidiennes Yahoo Finance, jusqu’à la dernière séance complète, avec la même fenêtre pour les trois séries. Afficher les dates effectivement utilisées.
- Comparer les cours de clôture ajustés des fractionnements sur les actions et les niveaux de clôture du Nasdaq Composite. La comparaison porte sur la performance de prix hors dividendes.
- Trier les dates et conserver les séances avec une valeur valide pour les trois séries. Écarter les jours non cotés et signaler les observations manquantes. Si deux dates communes sont séparées par une séance manquante, le rendement mesure la variation sur tout l’intervalle.
- Calculer les rendements entre observations communes, la performance cumulée, les courbes en base 100 et l’écart de performance cumulée de chaque action face à l’indice, en points de pourcentage.

## Dashboard Dash

Afficher les trois courbes sur un graphique, la performance cumulée de chaque série et les deux écarts face à l’indice. Un sélecteur de période recalcule les indicateurs et ramène la base 100 au premier jour commun de la fenêtre. Afficher les dates, la fréquence et les unités. Prévoir un message si la source est indisponible ou si la fenêtre sélectionnée contient moins de deux dates communes.

## Backlog initial

Les tâches ci-dessous sont à ouvrir dans les [Issues GitHub](https://github.com/romyc961/esilv-marketpulse-if7-totallyspies/issues). L’équipe indiquera dans chaque Issue un responsable et un reviewer distincts avant le développement. Chaque Pull Request devra renvoyer à son Issue.

| Tâche | Critère d’acceptation | Responsable et reviewer |
| --- | --- | --- |
| Initialiser le projet | Un clone propre permet d’installer les dépendances Python et d’exécuter les tests sous Linux. | À attribuer |
| Acquérir et aligner les données | Trois séries sont récupérées, normalisées et alignées. Les dates exclues et les erreurs sont signalées. | À attribuer |
| Calculer les indicateurs | Les trois courbes commencent à 100. Les rendements et les deux écarts sont vérifiés sur un échantillon déterministe. | À attribuer |
| Réaliser le dashboard | Les trois séries et les indicateurs sont lisibles. Le sélecteur de période et les messages d’erreur fonctionnent. | À attribuer |
| Configurer et vérifier la CI | Une Pull Request exécute Ruff et pytest hors ligne. Le lancement est reproduit depuis un clone propre. | À attribuer |

## Architecture et vérification

- `src/data/` pour l’acquisition, `src/analytics/` pour les calculs et `src/app/` pour Dash.
- `tests/` pour les tests et les données de test hors ligne, `scripts/` pour le lancement et `.github/workflows/` pour la CI.
- Procédure cible sous Linux avec Python 3.12. Créer un environnement virtuel avec `python3 -m venv .venv`, l’activer avec `source .venv/bin/activate`, puis installer les dépendances avec `python -m pip install -r requirements.txt`. Le script de lancement sera documenté dans le README une fois disponible. Vérifications prévues avec `ruff check .`, `ruff format --check .` et `pytest -q`.
- Principaux risques à traiter. Indisponibilité de Yahoo Finance, données manquantes et différences de calendrier. Les jeux de données de test seront identifiés comme tels. Le périmètre initial couvre l’exécution locale et la CI GitHub Actions.
