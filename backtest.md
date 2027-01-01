# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+2.10 %** | -36.20 % | -17.05 % |
| Valeur finale | 1020.98 € | 638.03 € | 829.50 € |

39 trades · réussite 46 % · gain moyen +0.62 % par trade · chute max 18.2 %
Signaux repérés au total (avant filtre de probabilité) : 323

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 39 | 46 % | +25.80 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | +14.99 % | -28.88 % | 19 | 63 % | 7.4 % |
| Deuxième moitié | -14.09 % | -10.58 % | 21 | 24 % | 18.1 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 39 | 46 % | +25.80 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| LINK | Tendance ↓ | 29/12 00h | 30/12 20h | 212 € | 🔴 -9.77 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 421 € | 🔴 -24.32 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 439 € | 🔴 -16.26 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 452 € | 🔴 -20.62 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 467 € | 🔴 -23.35 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 474 € | 🟢 +4.51 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 236 € | 🔴 -14.00 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 422 € | 🔴 -2.42 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 352 € | 🔴 -0.98 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 341 € | 🟢 +18.35 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 362 € | 🔴 -21.55 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 390 € | 🔴 -28.12 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 453 € | 🔴 -31.47 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 464 € | 🔴 -24.87 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 218 € | 🟢 +17.25 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 479 € | 🟢 +42.14 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 468 € | 🔴 -3.74 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 538 € | 🔴 -31.37 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 165 € | 🟢 +14.32 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 484 € | 🟢 +43.78 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 480 € | 🟢 +8.98 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 391 € | 🟢 +39.42 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 326 € | 🟢 +19.34 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 326 € | 🟢 +23.84 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 118 € | 🟢 +6.04 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 303 € | 🔴 -19.59 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 282 € | 🟢 +13.96 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 300 € | 🟢 +25.10 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 300 € | 🟢 +21.64 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 110 € | 🔴 -3.81 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 320 € | 🔴 -9.21 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 317 € | 🔴 -16.67 € (-5.3 %) | stop-loss |
| ETH | Tendance ↓ | 28/10 08h | 29/10 20h | 293 € | 🟢 +12.07 € (+4.1 %) | objectif |
| DOT | Tendance ↓ | 28/10 16h | 29/10 16h | 102 € | 🟢 +8.43 € (+8.3 %) | objectif |
| SOL | Tendance ↓ | 28/10 08h | 29/10 16h | 293 € | 🟢 +13.50 € (+4.6 %) | objectif |
| ADA | Tendance ↓ | 28/10 00h | 29/10 16h | 291 € | 🟢 +16.64 € (+5.7 %) | objectif |
| LINK | Tendance ↓ | 28/10 08h | 28/10 16h | 106 € | 🔴 -4.31 € (-4.1 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 301 € | 🔴 -12.29 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 301 € | 🔴 -4.79 € (-1.6 %) | stop-loss |
