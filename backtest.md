# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+11.36 %** | -34.56 % |
| Valeur finale | 1113.64 € | 654.40 € |

42 trades · réussite 52 % · gain moyen +0.91 % par trade · chute max 8.4 %
Signaux repérés au total (avant filtre de probabilité) : 376

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 11 | 45 % | -11.81 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.35 € |
| Tendance ↓ | 23 | 65 % | +147.83 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 16h | 309 € | 🟢 +40.66 € (+13.2 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 379 € | 🟢 +25.48 € (+6.7 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 239 € | 🟢 +15.37 € (+6.4 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 390 € | 🟢 +21.25 € (+5.5 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 393 € | 🔴 -11.00 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 406 € | 🔴 -17.28 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 296 € | 🟢 +1.76 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 355 € | 🟢 +13.58 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 363 € | 🟢 +9.54 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 405 € | 🔴 -23.61 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 257 € | 🟢 +22.21 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 361 € | 🟢 +32.65 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 358 € | 🟢 +6.71 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 126 € | 🔴 -5.78 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 277 € | 🔴 -6.50 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 275 € | 🟢 +16.32 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 275 € | 🟢 +20.12 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 120 € | 🟢 +4.85 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 281 € | 🔴 -2.98 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 254 € | 🔴 -16.38 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 289 € | 🔴 -13.19 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 122 € | 🟢 +10.21 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 139 € | 🟢 +10.00 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 263 € | 🔴 -5.74 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 136 € | 🔴 -4.73 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 299 € | 🔴 -8.59 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 296 € | 🔴 -15.55 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 298 € | 🔴 -1.24 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 299 € | 🔴 -1.73 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 294 € | 🟢 +8.66 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 294 € | 🟢 +0.41 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 02/10 20h | 07/10 20h | 266 € | 🟢 +0.81 € (+0.3 %) | durée max |
| DOT | Tendance | 04/10 04h | 06/10 20h | 128 € | 🔴 -7.63 € (-5.9 %) | stop-loss |
| XRP | Tendance | 04/10 00h | 06/10 20h | 313 € | 🔴 -10.85 € (-3.5 %) | stop-loss |
| ETH | Tendance | 02/10 20h | 06/10 20h | 309 € | 🔴 -9.99 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 97 € | 🔴 -2.15 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 308 € | 🟢 +4.86 € (+1.6 %) | durée max |
| DOT | Tendance | 02/10 00h | 02/10 12h | 261 € | 🔴 -17.90 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 296 € | 🟢 +11.51 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 308 € | 🟢 +9.79 € (+3.2 %) | objectif |
