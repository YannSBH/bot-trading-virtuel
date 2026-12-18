# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+7.73 %** | -40.13 % | -16.20 % |
| Valeur finale | 1077.31 € | 598.68 € | 837.99 € |

29 trades · réussite 48 % · gain moyen +1.22 % par trade · chute max 10.5 %
Signaux repérés au total (avant filtre de probabilité) : 348

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 5 | 20 % | -9.15 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 24 | 54 % | +94.89 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 324 € | 🔴 -0.90 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 354 € | 🟢 +19.08 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 377 € | 🔴 -22.41 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 406 € | 🔴 -29.24 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 418 € | 🔴 -28.98 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 426 € | 🔴 -22.84 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 246 € | 🟢 +19.54 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 440 € | 🟢 +38.69 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 430 € | 🔴 -3.43 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 493 € | 🔴 -28.73 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 199 € | 🟢 +17.22 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 442 € | 🟢 +39.97 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 438 € | 🟢 +8.20 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 359 € | 🟢 +36.22 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 295 € | 🟢 +17.49 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 295 € | 🟢 +21.56 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 277 € | 🟢 +14.21 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 275 € | 🔴 -17.76 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 262 € | 🟢 +12.94 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 198 € | 🟢 +16.59 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 225 € | 🟢 +16.26 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 139 € | 🔴 -4.81 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 297 € | 🔴 -8.53 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 294 € | 🔴 -15.45 € (-5.3 %) | stop-loss |
| AVAX | Tendance | 02/10 20h | 08/10 08h | 145 € | 🔴 -9.40 € (-6.5 %) | stop-loss |
| SOL | Tendance | 02/10 16h | 07/10 20h | 301 € | 🔴 -8.47 € (-2.8 %) | fin de tendance |
| XRP | Tendance | 05/10 12h | 06/10 20h | 281 € | 🔴 -9.62 € (-3.4 %) | stop-loss |
| ETH | Tendance | 02/10 20h | 06/10 20h | 301 € | 🔴 -9.75 € (-3.2 %) | stop-loss |
| ADA | Tendance | 02/10 20h | 05/10 08h | 253 € | 🟢 +28.09 € (+11.1 %) | objectif |
