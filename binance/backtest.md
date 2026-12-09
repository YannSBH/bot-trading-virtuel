# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+12.44 %** | -13.65 % | -0.61 % |
| Valeur finale | 1124.38 € | 863.46 € | 993.92 € |

39 trades · réussite 46 % · gain moyen +1.08 % par trade · chute max 13.0 %
Signaux repérés au total (avant filtre de probabilité) : 493

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -67.45 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 18 | 67 % | +236.76 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 389 € | 🟢 +45.41 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 226 € | 🟢 +13.77 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 421 € | 🟢 +35.10 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 392 € | 🟢 +35.89 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 232 € | 🔴 -6.02 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 244 € | 🔴 -11.49 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 435 € | 🔴 -24.23 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 259 € | 🟢 +24.45 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 362 € | 🟢 +34.15 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 372 € | 🟢 +26.75 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 365 € | 🟢 +9.22 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 339 € | 🟢 +31.27 € (+9.2 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 106 € | 🟢 +8.32 € (+7.9 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 90 € | 🔴 -5.17 € (-5.8 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 263 € | 🟢 +20.96 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 261 € | 🟢 +15.44 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 144 € | 🔴 -4.73 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 263 € | 🔴 -12.33 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 272 € | 🔴 -0.82 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 205 € | 🟢 +0.14 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 202 € | 🔴 -11.29 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 273 € | 🔴 -7.63 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 287 € | 🔴 -8.59 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 262 € | 🔴 -12.79 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 270 € | 🟢 +8.36 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 291 € | 🔴 -3.08 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 296 € | 🔴 -14.35 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 246 € | 🔴 -6.19 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 285 € | 🟢 +13.93 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 291 € | 🔴 -9.25 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 291 € | 🔴 -16.12 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 304 € | 🔴 -9.33 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 296 € | 🟢 +16.95 € (+5.7 %) | objectif |
| DOGE | Cassure | 03/09 08h | 04/09 08h | 69 € | 🔴 -2.90 € (-4.2 %) | stop-loss |
| ADA | Cassure | 03/09 08h | 04/09 08h | 322 € | 🔴 -16.13 € (-5.0 %) | stop-loss |
| XRP | Cassure | 03/09 08h | 04/09 08h | 322 € | 🔴 -15.01 € (-4.7 %) | stop-loss |
| BTC | Cassure | 03/09 08h | 04/09 08h | 322 € | 🔴 -9.25 € (-2.9 %) | stop-loss |
| AVAX | Cassure | 19/08 16h | 20/08 12h | 281 € | 🟢 +17.88 € (+6.4 %) | objectif |
| ADA | Cassure | 19/08 16h | 20/08 12h | 247 € | 🟢 +18.02 € (+7.3 %) | objectif |
