# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-2.87 %** | -24.91 % |
| Valeur finale | 971.30 € | 750.89 € |

9 trades · réussite 44 % · gain moyen -1.59 % par trade · chute max 5.2 %
Signaux repérés au total (avant filtre de probabilité) : 116

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 9 | 44 % | -28.71 € |
| Cassure | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| AVAX | Tendance | 05/10 16h | 08/10 00h | 111 € | 🔴 -4.76 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 284 € | 🔴 -17.39 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 309 € | 🔴 -10.60 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 309 € | 🔴 -9.98 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 123 € | 🟢 +2.50 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 277 € | 🟢 +5.79 € (+2.1 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 298 € | 🟢 +1.02 € (+0.3 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 298 € | 🟢 +9.86 € (+3.3 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 102 € | 🔴 -5.15 € (-5.1 %) | stop-loss |
