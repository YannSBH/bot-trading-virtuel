# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-0.81 %** | -24.78 % |
| Valeur finale | 991.87 € | 752.20 € |

36 trades · réussite 42 % · gain moyen -0.27 % par trade · chute max 10.1 %
Signaux repérés au total (avant filtre de probabilité) : 357

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 11 | 36 % | -15.21 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.09 € |
| Tendance ↓ | 17 | 53 % | +25.17 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 375 € | 🔴 -10.50 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 387 € | 🔴 -16.49 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 305 € | 🟢 +1.82 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 339 € | 🟢 +12.96 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 347 € | 🟢 +9.11 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 386 € | 🔴 -22.51 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 267 € | 🟢 +23.14 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 344 € | 🟢 +31.09 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 341 € | 🟢 +6.39 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 142 € | 🔴 -6.55 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 264 € | 🔴 -6.20 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 262 € | 🟢 +15.56 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 262 € | 🟢 +19.19 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 136 € | 🟢 +5.52 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 268 € | 🔴 -2.84 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 242 € | 🔴 -15.61 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 275 € | 🔴 -12.57 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 262 € | 🔴 -5.70 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 139 € | 🔴 -4.82 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 297 € | 🔴 -8.53 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 294 € | 🔴 -15.45 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 296 € | 🔴 -1.23 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 297 € | 🔴 -1.72 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 292 € | 🟢 +8.61 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 292 € | 🟢 +0.41 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 02/10 20h | 07/10 20h | 96 € | 🟢 +0.29 € (+0.3 %) | durée max |
| SOL | Tendance | 05/10 12h | 06/10 20h | 307 € | 🔴 -9.91 € (-3.2 %) | stop-loss |
| XRP | Tendance | 04/10 00h | 06/10 20h | 208 € | 🔴 -7.23 € (-3.5 %) | stop-loss |
| ETH | Tendance | 02/10 20h | 06/10 20h | 219 € | 🔴 -7.09 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 237 € | 🔴 -5.25 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 308 € | 🟢 +4.85 € (+1.6 %) | durée max |
| LINK | Tendance | 30/09 16h | 02/10 12h | 169 € | 🔴 -10.83 € (-6.4 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 295 € | 🟢 +11.48 € (+3.9 %) | objectif |
| BTC | Tendance | 25/09 12h | 30/09 12h | 170 € | 🔴 -1.12 € (-0.7 %) | durée max |
| LINK | Tendance | 28/09 04h | 28/09 12h | 290 € | 🟢 +24.84 € (+8.6 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 301 € | 🔴 -15.24 € (-5.1 %) | stop-loss |
