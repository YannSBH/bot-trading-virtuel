# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+10.56 %** | -33.22 % |
| Valeur finale | 1105.58 € | 667.78 € |

42 trades · réussite 50 % · gain moyen +0.76 % par trade · chute max 9.9 %
Signaux repérés au total (avant filtre de probabilité) : 377

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 13 | 46 % | +1.44 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.10 € |
| Tendance ↓ | 21 | 62 % | +126.20 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 16h | 305 € | 🟢 +40.09 € (+13.2 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 374 € | 🟢 +25.12 € (+6.7 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 243 € | 🟢 +15.61 € (+6.4 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 384 € | 🟢 +20.95 € (+5.5 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 387 € | 🔴 -10.85 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 400 € | 🔴 -17.04 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 299 € | 🟢 +1.78 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 350 € | 🟢 +13.39 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 358 € | 🟢 +9.41 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 399 € | 🔴 -23.27 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 260 € | 🟢 +22.50 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 356 € | 🟢 +32.16 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 353 € | 🟢 +6.61 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 131 € | 🔴 -6.02 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 273 € | 🔴 -6.41 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 271 € | 🟢 +16.09 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 271 € | 🟢 +19.83 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 125 € | 🟢 +5.06 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 277 € | 🔴 -2.94 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 250 € | 🔴 -16.14 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 285 € | 🔴 -13.00 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 271 € | 🔴 -5.90 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 126 € | 🔴 -4.39 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 307 € | 🔴 -8.83 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 304 € | 🔴 -15.98 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 306 € | 🔴 -1.27 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 307 € | 🔴 -1.78 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 302 € | 🟢 +8.90 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 302 € | 🟢 +0.42 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 86 € | 🔴 -3.67 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 302 € | 🔴 -18.49 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 329 € | 🔴 -11.26 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 329 € | 🔴 -10.61 € (-3.2 %) | stop-loss |
| ADA | Tendance | 02/10 20h | 05/10 08h | 256 € | 🟢 +28.40 € (+11.1 %) | objectif |
| DOT | Tendance | 29/09 20h | 04/10 20h | 102 € | 🟢 +2.08 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 297 € | 🟢 +6.21 € (+2.1 %) | durée max |
| ETH | Tendance | 29/09 12h | 04/10 12h | 299 € | 🟢 +1.57 € (+0.5 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 299 € | 🟢 +9.91 € (+3.3 %) | objectif |
| ADA | Tendance | 24/09 08h | 29/09 08h | 132 € | 🔴 -3.25 € (-2.5 %) | durée max |
| XRP | Tendance | 24/09 08h | 29/09 08h | 266 € | 🔴 -0.41 € (-0.2 %) | durée max |
