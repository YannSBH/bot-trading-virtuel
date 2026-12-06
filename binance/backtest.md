# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+8.32 %** | -22.37 % |
| Valeur finale | 1083.18 € | 776.34 € |

55 trades · réussite 47 % · gain moyen +0.44 % par trade · chute max 13.6 %
Signaux repérés au total (avant filtre de probabilité) : 567

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -66.51 € |
| Rebond | 15 | 47 % | -24.55 € |
| Tendance ↓ | 19 | 68 % | +174.27 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 338 € | 🟢 +39.44 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 296 € | 🔴 -22.43 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 374 € | 🟢 +22.77 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 245 € | 🟢 +16.94 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 383 € | 🟢 +23.18 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 386 € | 🔴 -10.00 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 398 € | 🔴 -15.80 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 263 € | 🔴 -4.17 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 392 € | 🟢 +3.51 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 364 € | 🟢 +10.62 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 403 € | 🔴 -22.43 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 153 € | 🟢 +5.21 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 309 € | 🔴 -0.21 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 260 € | 🟢 +12.57 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 289 € | 🟢 +13.86 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 44 € | 🔴 -2.57 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 286 € | 🟢 +27.08 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 317 € | 🟢 +29.86 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 326 € | 🟢 +23.46 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 320 € | 🟢 +8.49 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 197 € | 🟢 +0.86 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 193 € | 🟢 +3.44 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 196 € | 🟢 +3.07 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 274 € | 🔴 -0.52 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 326 € | 🔴 -16.62 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 172 € | 🟢 +15.82 € (+9.2 %) | objectif |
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
