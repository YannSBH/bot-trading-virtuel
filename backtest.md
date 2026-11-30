# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-5.81 %** | -23.86 % |
| Valeur finale | 941.90 € | 761.40 € |

16 trades · réussite 38 % · gain moyen -1.24 % par trade · chute max 8.1 %
Signaux repérés au total (avant filtre de probabilité) : 179

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 8 | 50 % | -25.18 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -32.90 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Rebond | 13/11 04h | 14/11 08h | 349 € | 🔴 -16.07 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 280 € | 🔴 -6.57 € (-2.4 %) | stop-loss |
| ETH | Rebond | 10/11 12h | 12/11 12h | 282 € | 🔴 -2.99 € (-1.1 %) | pas de rebond |
| ETH | Rebond | 08/11 20h | 10/11 08h | 289 € | 🔴 -13.22 € (-4.6 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 290 € | 🔴 -1.20 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 291 € | 🔴 -1.68 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 286 € | 🟢 +8.43 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 286 € | 🟢 +0.40 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 108 € | 🔴 -4.63 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 286 € | 🔴 -17.52 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 312 € | 🔴 -10.67 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 312 € | 🔴 -10.05 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 116 € | 🟢 +2.38 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 220 € | 🟢 +4.60 € (+2.1 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 218 € | 🟢 +0.75 € (+0.3 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 301 € | 🟢 +9.96 € (+3.3 %) | objectif |
