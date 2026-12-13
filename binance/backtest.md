# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+24.22 %** | -15.30 % | +4.46 % |
| Valeur finale | 1242.22 € | 847.00 € | 1044.61 € |

38 trades · réussite 53 % · gain moyen +1.79 % par trade · chute max 11.3 %
Signaux repérés au total (avant filtre de probabilité) : 491

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 17 | 29 % | -45.73 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 21 | 71 % | +307.58 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 450 € | 🟢 +52.57 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 185 € | 🟢 +11.28 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 483 € | 🟢 +40.23 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 449 € | 🟢 +41.12 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 190 € | 🔴 -4.93 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 199 € | 🔴 -9.41 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 500 € | 🔴 -27.85 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 221 € | 🟢 +20.88 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 417 € | 🟢 +39.27 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 428 € | 🟢 +30.80 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 420 € | 🟢 +10.59 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 378 € | 🟢 +34.82 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 203 € | 🟢 +15.45 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 253 € | 🟢 +19.97 € (+7.9 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 230 € | 🟢 +11.02 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 277 € | 🟢 +13.20 € (+4.8 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 216 € | 🔴 -12.41 € (-5.8 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 276 € | 🟢 +21.95 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 274 € | 🟢 +16.16 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 129 € | 🔴 -4.22 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 276 € | 🔴 -12.91 € (-4.7 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 289 € | 🔴 -8.63 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 263 € | 🔴 -12.85 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 255 € | 🟢 +7.89 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 292 € | 🔴 -3.09 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 298 € | 🔴 -14.43 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 247 € | 🔴 -6.22 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 287 € | 🟢 +14.01 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 292 € | 🔴 -9.30 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 293 € | 🔴 -16.22 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 305 € | 🔴 -9.38 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 298 € | 🟢 +17.05 € (+5.7 %) | objectif |
| DOGE | Cassure | 03/09 08h | 04/09 08h | 67 € | 🔴 -2.79 € (-4.2 %) | stop-loss |
| ADA | Cassure | 03/09 08h | 04/09 08h | 324 € | 🔴 -16.22 € (-5.0 %) | stop-loss |
| XRP | Cassure | 03/09 08h | 04/09 08h | 324 € | 🔴 -15.10 € (-4.7 %) | stop-loss |
| BTC | Cassure | 03/09 08h | 04/09 08h | 324 € | 🔴 -9.30 € (-2.9 %) | stop-loss |
| AVAX | Cassure | 19/08 16h | 20/08 12h | 300 € | 🟢 +19.14 € (+6.4 %) | objectif |
| ADA | Cassure | 19/08 16h | 20/08 12h | 270 € | 🟢 +19.71 € (+7.3 %) | objectif |
