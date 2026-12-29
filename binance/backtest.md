# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+22.71 %** | -18.16 % | +2.28 % |
| Valeur finale | 1227.14 € | 818.43 € | 1022.79 € |

38 trades · réussite 45 % · gain moyen +1.62 % par trade · chute max 13.3 %
Signaux repérés au total (avant filtre de probabilité) : 500

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 6 | 17 % | -38.26 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 32 | 50 % | +246.17 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.83 % | +23.63 % | 6 | 17 % | 5.3 % |
| Deuxième moitié | +28.56 % | -32.98 % | 32 | 50 % | 13.4 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 6 | 17 % | -38.26 € |
| Paris à la baisse | 32 | 50 % | +246.17 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| OR | Tendance ↓ | 27/12 16h | 27/12 20h | 197 € | 🔴 -2.05 € (-1.1 %) | stop-loss |
| OR | Tendance ↓ | 17/12 08h | 27/12 08h | 405 € | 🔴 -2.53 € (-0.6 %) | durée max |
| ADA | Tendance ↓ | 22/12 20h | 24/12 04h | 254 € | 🔴 -10.97 € (-4.3 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 590 € | 🔴 -25.11 € (-4.3 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 612 € | 🔴 -28.78 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 506 € | 🔴 -4.75 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 375 € | 🔴 -4.41 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 405 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 468 € | 🟢 +54.56 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 173 € | 🟢 +10.54 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 500 € | 🟢 +41.64 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 464 € | 🟢 +42.56 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 178 € | 🔴 -4.61 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 186 € | 🔴 -8.79 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 518 € | 🔴 -28.86 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 210 € | 🟢 +19.81 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 432 € | 🟢 +40.69 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 444 € | 🟢 +31.92 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 435 € | 🟢 +10.97 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 388 € | 🟢 +35.79 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 256 € | 🟢 +19.47 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 296 € | 🟢 +23.33 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 135 € | 🟢 +11.87 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 284 € | 🟢 +15.35 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 271 € | 🔴 -15.61 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 256 € | 🟢 +17.81 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 272 € | 🟢 +21.64 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 270 € | 🟢 +15.94 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 134 € | 🔴 -4.38 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 272 € | 🔴 -12.73 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 278 € | 🔴 -10.32 € (-3.7 %) | stop-loss |
| OR | Tendance ↓ | 26/10 16h | 27/10 08h | 276 € | 🔴 -3.78 € (-1.4 %) | stop-loss |
| LINK | Cassure | 21/09 16h | 23/09 08h | 292 € | 🔴 -14.15 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 243 € | 🔴 -6.10 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 13/09 12h | 14/09 16h | 295 € | 🔴 -9.38 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 296 € | 🔴 -16.37 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 308 € | 🔴 -9.47 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 300 € | 🟢 +17.21 € (+5.7 %) | objectif |
