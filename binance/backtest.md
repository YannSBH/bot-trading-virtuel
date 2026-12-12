# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+24.70 %** | -14.65 % | +5.03 % |
| Valeur finale | 1247.04 € | 853.54 € | 1050.29 € |

38 trades · réussite 53 % · gain moyen +1.79 % par trade · chute max 11.3 %
Signaux repérés au total (avant filtre de probabilité) : 489

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 17 | 29 % | -48.56 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 21 | 71 % | +305.94 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 447 € | 🟢 +52.22 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 187 € | 🟢 +11.41 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 480 € | 🟢 +39.98 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 446 € | 🟢 +40.86 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 192 € | 🔴 -4.99 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 202 € | 🔴 -9.52 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 497 € | 🔴 -27.68 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 223 € | 🟢 +21.07 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 414 € | 🟢 +39.02 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 426 € | 🟢 +30.60 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 417 € | 🟢 +10.52 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 375 € | 🟢 +34.61 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 202 € | 🟢 +15.40 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 252 € | 🟢 +19.91 € (+7.9 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 230 € | 🟢 +11.03 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 275 € | 🟢 +13.11 € (+4.8 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 215 € | 🔴 -12.37 € (-5.8 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 274 € | 🟢 +21.82 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 272 € | 🟢 +16.07 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 131 € | 🔴 -4.29 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 274 € | 🔴 -12.84 € (-4.7 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 287 € | 🔴 -8.58 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 261 € | 🔴 -12.77 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 246 € | 🟢 +7.61 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 290 € | 🔴 -3.07 € (-1.1 %) | cassure ratée |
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
