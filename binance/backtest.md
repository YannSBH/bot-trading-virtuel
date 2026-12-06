# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+8.63 %** | -19.32 % |
| Valeur finale | 1086.29 € | 806.80 € |

55 trades · réussite 47 % · gain moyen +0.44 % par trade · chute max 13.4 %
Signaux repérés au total (avant filtre de probabilité) : 562

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -66.51 € |
| Rebond | 15 | 47 % | -24.66 € |
| Tendance ↓ | 19 | 68 % | +177.47 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 340 € | 🟢 +39.66 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 298 € | 🔴 -22.56 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 376 € | 🟢 +22.90 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 243 € | 🟢 +16.83 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 385 € | 🟢 +23.31 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 388 € | 🔴 -10.06 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 400 € | 🔴 -15.90 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 261 € | 🔴 -4.15 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 394 € | 🟢 +3.53 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 366 € | 🟢 +10.68 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 405 € | 🔴 -22.56 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 151 € | 🟢 +5.14 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 311 € | 🔴 -0.21 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 262 € | 🟢 +12.64 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 290 € | 🟢 +13.94 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 44 € | 🔴 -2.58 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 285 € | 🟢 +26.98 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 319 € | 🟢 +30.04 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 328 € | 🟢 +23.59 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 322 € | 🟢 +8.54 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 198 € | 🟢 +0.87 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 194 € | 🟢 +3.46 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 197 € | 🟢 +3.08 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 276 € | 🔴 -0.52 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 328 € | 🔴 -16.71 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 202 € | 🟢 +18.58 € (+9.2 %) | objectif |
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
