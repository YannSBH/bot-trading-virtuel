# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+25.85 %** | -15.97 % | +4.94 % |
| Valeur finale | 1258.52 € | 840.28 € | 1049.40 € |

39 trades · réussite 46 % · gain moyen +1.70 % par trade · chute max 13.3 %
Signaux repérés au total (avant filtre de probabilité) : 501

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 7 | 29 % | -24.72 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 32 | 50 % | +252.57 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -2.47 % | +29.10 % | 7 | 29 % | 3.9 % |
| Deuxième moitié | +29.71 % | -34.03 % | 32 | 50 % | 13.4 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 7 | 29 % | -24.72 € |
| Paris à la baisse | 32 | 50 % | +252.57 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| OR | Tendance ↓ | 27/12 16h | 27/12 20h | 183 € | 🔴 -1.91 € (-1.1 %) | stop-loss |
| OR | Tendance ↓ | 17/12 08h | 27/12 08h | 418 € | 🔴 -2.61 € (-0.6 %) | durée max |
| ADA | Tendance ↓ | 22/12 20h | 24/12 04h | 241 € | 🔴 -10.43 € (-4.3 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 609 € | 🔴 -25.93 € (-4.3 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 632 € | 🔴 -29.74 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 523 € | 🔴 -4.91 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 366 € | 🔴 -4.30 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 418 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 482 € | 🟢 +56.30 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 162 € | 🟢 +9.88 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 514 € | 🟢 +42.87 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 478 € | 🟢 +43.81 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 167 € | 🔴 -4.32 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 175 € | 🔴 -8.25 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 534 € | 🔴 -29.73 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 200 € | 🟢 +18.86 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 445 € | 🟢 +41.92 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 458 € | 🟢 +32.89 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 448 € | 🟢 +11.30 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 399 € | 🟢 +36.81 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 263 € | 🟢 +19.99 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 304 € | 🟢 +24.01 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 125 € | 🟢 +11.01 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 292 € | 🟢 +15.80 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 279 € | 🔴 -16.02 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 263 € | 🟢 +18.31 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 280 € | 🟢 +22.25 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 277 € | 🟢 +16.39 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 124 € | 🔴 -4.06 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 280 € | 🔴 -13.09 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 286 € | 🔴 -10.61 € (-3.7 %) | stop-loss |
| OR | Tendance ↓ | 26/10 16h | 27/10 08h | 284 € | 🔴 -3.88 € (-1.4 %) | stop-loss |
| LINK | Cassure | 21/09 16h | 23/09 08h | 300 € | 🔴 -14.57 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 250 € | 🔴 -6.28 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 290 € | 🟢 +14.14 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 295 € | 🔴 -9.38 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 296 € | 🔴 -16.37 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 308 € | 🔴 -9.47 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 300 € | 🟢 +17.21 € (+5.7 %) | objectif |
