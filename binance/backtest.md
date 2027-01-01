# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+25.63 %** | -29.02 % | -1.69 % |
| Valeur finale | 1256.33 € | 709.78 € | 983.05 € |

34 trades · réussite 47 % · gain moyen +1.98 % par trade · chute max 14.8 %
Signaux repérés au total (avant filtre de probabilité) : 515

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 34 | 47 % | +235.17 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -0.31 % | +4.36 % | 0 | 0 % | 1.0 % |
| Deuxième moitié | +28.12 % | -31.73 % | 32 | 50 % | 14.7 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 34 | 47 % | +235.17 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| LINK | Tendance ↓ | 29/12 04h | 30/12 20h | 154 € | 🔴 -5.47 € (-3.5 %) | stop-loss |
| AVAX | Tendance ↓ | 27/12 16h | 30/12 20h | 617 € | 🔴 -23.90 € (-3.9 %) | stop-loss |
| OR | Tendance ↓ | 27/12 16h | 27/12 20h | 156 € | 🔴 -1.63 € (-1.1 %) | stop-loss |
| OR | Tendance ↓ | 17/12 08h | 27/12 08h | 444 € | 🔴 -2.77 € (-0.6 %) | durée max |
| ADA | Tendance ↓ | 22/12 20h | 24/12 04h | 217 € | 🔴 -9.37 € (-4.3 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 645 € | 🔴 -27.48 € (-4.3 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 669 € | 🔴 -31.47 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 555 € | 🔴 -5.21 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 348 € | 🔴 -4.09 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 444 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 510 € | 🟢 +59.55 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 142 € | 🟢 +8.63 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 542 € | 🟢 +45.16 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 504 € | 🟢 +46.14 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 145 € | 🔴 -3.77 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 153 € | 🔴 -7.20 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 563 € | 🔴 -31.35 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 180 € | 🟢 +17.03 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 469 € | 🟢 +44.22 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 483 € | 🟢 +34.71 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 472 € | 🟢 +11.92 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 420 € | 🟢 +38.70 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 275 € | 🟢 +20.96 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 321 € | 🟢 +25.28 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 107 € | 🟢 +9.39 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 308 € | 🟢 +16.65 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 292 € | 🔴 -16.80 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 276 € | 🟢 +19.24 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 294 € | 🟢 +23.38 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 291 € | 🟢 +17.21 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 106 € | 🔴 -3.46 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 294 € | 🔴 -13.75 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 300 € | 🔴 -11.16 € (-3.7 %) | stop-loss |
| OR | Tendance ↓ | 26/10 16h | 27/10 08h | 298 € | 🔴 -4.08 € (-1.4 %) | stop-loss |
