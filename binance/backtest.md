# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+16.67 %** | -16.62 % | +0.03 % |
| Valeur finale | 1166.74 € | 833.76 € | 1000.25 € |

37 trades · réussite 46 % · gain moyen +1.08 % par trade · chute max 13.4 %
Signaux repérés au total (avant filtre de probabilité) : 500

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -66.51 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 16 | 69 % | +233.26 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 387 € | 🟢 +45.22 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 227 € | 🟢 +13.84 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 420 € | 🟢 +34.96 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 390 € | 🟢 +35.75 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 233 € | 🔴 -6.05 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 245 € | 🔴 -11.55 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 433 € | 🔴 -24.14 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 260 € | 🟢 +24.54 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 361 € | 🟢 +34.01 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 371 € | 🟢 +26.65 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 364 € | 🟢 +9.18 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 341 € | 🟢 +31.44 € (+9.2 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 264 € | 🟢 +21.00 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 262 € | 🟢 +15.47 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 144 € | 🔴 -4.71 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 264 € | 🔴 -12.35 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 275 € | 🔴 -0.83 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 143 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 263 € | 🔴 -14.76 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 275 € | 🔴 -7.70 € (-2.8 %) | stop-loss |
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
