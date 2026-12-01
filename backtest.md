# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-2.50 %** | -22.42 % |
| Valeur finale | 975.04 € | 775.84 € |

35 trades · réussite 49 % · gain moyen +0.20 % par trade · chute max 8.2 %
Signaux repérés au total (avant filtre de probabilité) : 359

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 8 | 50 % | -28.79 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.36 € |
| Tendance ↓ | 19 | 58 % | +45.45 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 380 € | 🔴 -10.64 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 393 € | 🔴 -16.71 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 303 € | 🟢 +1.80 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 343 € | 🟢 +13.14 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 351 € | 🟢 +9.23 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 391 € | 🔴 -22.82 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 264 € | 🟢 +22.89 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 349 € | 🟢 +31.52 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 346 € | 🟢 +6.48 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 138 € | 🔴 -6.34 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 268 € | 🔴 -6.29 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 266 € | 🟢 +15.77 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 266 € | 🟢 +19.44 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 132 € | 🟢 +5.34 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 271 € | 🔴 -2.88 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 245 € | 🔴 -15.83 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 279 € | 🔴 -12.74 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 120 € | 🟢 +10.03 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 136 € | 🟢 +9.83 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 254 € | 🔴 -5.55 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 148 € | 🔴 -5.15 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 288 € | 🔴 -8.30 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 286 € | 🔴 -15.02 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 288 € | 🔴 -1.20 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 289 € | 🔴 -1.67 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 284 € | 🟢 +8.37 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 284 € | 🟢 +0.39 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 111 € | 🔴 -4.76 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 284 € | 🔴 -17.39 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 309 € | 🔴 -10.59 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 309 € | 🔴 -9.98 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 74 € | 🟢 +1.51 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 139 € | 🟢 +2.91 € (+2.1 %) | durée max |
| ETH | Tendance | 29/09 12h | 04/10 12h | 190 € | 🟢 +1.00 € (+0.5 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 257 € | 🟢 +8.51 € (+3.3 %) | objectif |
