# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-2.68 %** | -23.32 % |
| Valeur finale | 973.23 € | 766.75 € |

8 trades · réussite 50 % · gain moyen -1.16 % par trade · chute max 4.7 %
Signaux repérés au total (avant filtre de probabilité) : 120

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 8 | 50 % | -26.77 € |
| Cassure | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| AVAX | Tendance | 05/10 16h | 08/10 00h | 110 € | 🔴 -4.69 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 285 € | 🔴 -17.46 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 311 € | 🔴 -10.64 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 311 € | 🔴 -10.02 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 93 € | 🟢 +1.90 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 176 € | 🟢 +3.67 € (+2.1 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 148 € | 🟢 +0.51 € (+0.3 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 301 € | 🟢 +9.96 € (+3.3 %) | objectif |
