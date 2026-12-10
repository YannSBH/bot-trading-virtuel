# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+15.82 %** | -14.59 % | +0.61 % |
| Valeur finale | 1158.17 € | 854.07 € | 1006.12 € |

37 trades · réussite 46 % · gain moyen +1.08 % par trade · chute max 12.5 %
Signaux repérés au total (avant filtre de probabilité) : 487

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -57.20 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 16 | 69 % | +237.14 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 396 € | 🟢 +46.21 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 222 € | 🟢 +13.51 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 428 € | 🟢 +35.68 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 398 € | 🟢 +36.48 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 228 € | 🔴 -5.91 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 239 € | 🔴 -11.27 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 442 € | 🔴 -24.64 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 255 € | 🟢 +24.08 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 368 € | 🟢 +34.72 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 378 € | 🟢 +27.21 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 371 € | 🟢 +9.37 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 342 € | 🟢 +31.59 € (+9.2 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 269 € | 🟢 +21.42 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 267 € | 🟢 +15.78 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 137 € | 🔴 -4.49 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 269 € | 🔴 -12.60 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 275 € | 🔴 -0.83 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 157 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 113 € | 🔴 -6.31 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 244 € | 🔴 -6.84 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 290 € | 🔴 -8.67 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 264 € | 🔴 -12.91 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 273 € | 🟢 +8.44 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 294 € | 🔴 -3.11 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 299 € | 🔴 -14.49 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 248 € | 🔴 -6.25 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 288 € | 🟢 +14.07 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 294 € | 🔴 -9.34 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 294 € | 🔴 -16.29 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 307 € | 🔴 -9.42 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 299 € | 🟢 +17.12 € (+5.7 %) | objectif |
| DOGE | Cassure | 03/09 08h | 04/09 08h | 65 € | 🔴 -2.71 € (-4.2 %) | stop-loss |
| ADA | Cassure | 03/09 08h | 04/09 08h | 325 € | 🔴 -16.29 € (-5.0 %) | stop-loss |
| XRP | Cassure | 03/09 08h | 04/09 08h | 325 € | 🔴 -15.16 € (-4.7 %) | stop-loss |
| BTC | Cassure | 03/09 08h | 04/09 08h | 325 € | 🔴 -9.34 € (-2.9 %) | stop-loss |
| AVAX | Cassure | 19/08 16h | 20/08 12h | 300 € | 🟢 +19.14 € (+6.4 %) | objectif |
| ADA | Cassure | 19/08 16h | 20/08 12h | 300 € | 🟢 +21.89 € (+7.3 %) | objectif |
