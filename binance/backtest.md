# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+7.87 %** | -21.30 % |
| Valeur finale | 1078.70 € | 787.04 € |

55 trades · réussite 47 % · gain moyen +0.44 % par trade · chute max 14.0 %
Signaux repérés au total (avant filtre de probabilité) : 565

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -66.51 € |
| Rebond | 15 | 47 % | -24.39 € |
| Tendance ↓ | 19 | 68 % | +169.61 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 335 € | 🟢 +39.13 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 294 € | 🔴 -22.25 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 371 € | 🟢 +22.58 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 247 € | 🟢 +17.08 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 380 € | 🟢 +22.99 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 382 € | 🔴 -9.92 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 394 € | 🔴 -15.67 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 265 € | 🔴 -4.20 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 389 € | 🟢 +3.48 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 361 € | 🟢 +10.53 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 399 € | 🔴 -22.24 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 156 € | 🟢 +5.31 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 306 € | 🔴 -0.21 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 258 € | 🟢 +12.47 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 286 € | 🟢 +13.74 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 43 € | 🔴 -2.55 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 288 € | 🟢 +27.21 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 314 € | 🟢 +29.61 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 323 € | 🟢 +23.26 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 318 € | 🟢 +8.42 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 195 € | 🟢 +0.86 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 191 € | 🟢 +3.41 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 194 € | 🟢 +3.04 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 272 € | 🔴 -0.52 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 324 € | 🔴 -16.48 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 129 € | 🟢 +11.85 € (+9.2 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 327 € | 🔴 -14.88 € (-4.6 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 268 € | 🔴 -12.40 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 06/11 12h | 267 € | 🟢 +6.91 € (+2.6 %) | durée max |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 265 € | 🟢 +15.67 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 139 € | 🔴 -4.57 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 267 € | 🔴 -12.51 € (-4.7 %) | stop-loss |
| OR | Rebond | 23/10 00h | 25/10 00h | 266 € | 🔴 -2.49 € (-0.9 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 262 € | 🟢 +8.56 € (+3.3 %) | rebond atteint |
| BTC | Cassure | 01/10 20h | 06/10 12h | 275 € | 🔴 -0.83 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 143 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 263 € | 🔴 -14.76 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 275 € | 🔴 -7.70 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 290 € | 🔴 -8.67 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 264 € | 🔴 -12.91 € (-4.9 %) | cassure ratée |
