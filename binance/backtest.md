# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+14.67 %** | -17.14 % |
| Valeur finale | 1146.71 € | 828.63 € |

59 trades · réussite 51 % · gain moyen +0.84 % par trade · chute max 12.2 %
Signaux repérés au total (avant filtre de probabilité) : 556

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -59.43 € |
| Rebond | 15 | 47 % | -28.20 € |
| Tendance ↓ | 23 | 74 % | +234.33 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 377 € | 🟢 +44.04 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 331 € | 🔴 -25.10 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 419 € | 🟢 +25.51 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 211 € | 🟢 +14.63 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 429 € | 🟢 +25.97 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 432 € | 🔴 -11.22 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 447 € | 🔴 -17.75 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 231 € | 🔴 -3.67 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 439 € | 🟢 +3.93 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 408 € | 🟢 +11.89 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 453 € | 🔴 -25.21 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 107 € | 🟢 +3.67 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 347 € | 🔴 -0.23 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 292 € | 🟢 +14.11 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 324 € | 🟢 +15.55 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 49 € | 🔴 -2.85 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 263 € | 🟢 +24.86 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 356 € | 🟢 +33.56 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 367 € | 🟢 +26.38 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 360 € | 🟢 +9.53 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 221 € | 🟢 +0.97 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 216 € | 🟢 +3.86 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 220 € | 🟢 +3.44 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 308 € | 🔴 -0.59 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 367 € | 🔴 -18.67 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 255 € | 🟢 +23.52 € (+9.2 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 349 € | 🔴 -15.93 € (-4.6 %) | stop-loss |
| ADA | Tendance ↓ | 11/11 16h | 14/11 08h | 139 € | 🟢 +10.79 € (+7.8 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 140 € | 🟢 +10.69 € (+7.6 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 221 € | 🟢 +10.58 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 220 € | 🟢 +10.48 € (+4.8 %) | objectif |
| ETH | Rebond | 08/11 20h | 10/11 08h | 272 € | 🔴 -12.59 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 06/11 12h | 272 € | 🟢 +7.02 € (+2.6 %) | durée max |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 269 € | 🟢 +15.91 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 134 € | 🔴 -4.40 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 272 € | 🔴 -12.71 € (-4.7 %) | stop-loss |
| OR | Rebond | 23/10 00h | 25/10 00h | 271 € | 🔴 -2.53 € (-0.9 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 266 € | 🟢 +8.69 € (+3.3 %) | rebond atteint |
| BTC | Cassure | 01/10 20h | 06/10 12h | 275 € | 🔴 -0.83 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 192 € | 🟢 +0.13 € (+0.1 %) | cassure ratée |
