# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-3.08 %** | -23.18 % |
| Valeur finale | 969.21 € | 768.15 € |

38 trades · réussite 45 % · gain moyen +0.05 % par trade · chute max 9.7 %
Signaux repérés au total (avant filtre de probabilité) : 360

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 11 | 36 % | -45.48 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.32 € |
| Tendance ↓ | 19 | 58 % | +45.82 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 367 € | 🔴 -10.29 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 379 € | 🔴 -16.15 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 309 € | 🟢 +1.84 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 332 € | 🟢 +12.70 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 340 € | 🟢 +8.93 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 378 € | 🔴 -22.05 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 272 € | 🟢 +23.52 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 337 € | 🟢 +30.43 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 334 € | 🟢 +6.26 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 149 € | 🔴 -6.86 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 259 € | 🔴 -6.08 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 257 € | 🟢 +15.25 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 257 € | 🟢 +18.79 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 143 € | 🟢 +5.79 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 262 € | 🔴 -2.78 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 237 € | 🔴 -15.29 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 269 € | 🔴 -12.30 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 118 € | 🟢 +9.86 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 134 € | 🟢 +9.66 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 246 € | 🔴 -5.36 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 160 € | 🔴 -5.55 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 279 € | 🔴 -8.01 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 276 € | 🔴 -14.51 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 278 € | 🔴 -1.15 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 279 € | 🔴 -1.61 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 274 € | 🟢 +8.08 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 274 € | 🟢 +0.38 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 125 € | 🔴 -5.33 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 274 € | 🔴 -16.80 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 299 € | 🔴 -10.23 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 299 € | 🔴 -9.64 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 127 € | 🔴 -2.82 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 200 € | 🟢 +3.15 € (+1.6 %) | durée max |
| DOT | Tendance | 02/10 00h | 02/10 12h | 252 € | 🔴 -17.28 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 194 € | 🟢 +7.54 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 300 € | 🟢 +9.51 € (+3.2 %) | objectif |
| LINK | Tendance | 28/09 04h | 28/09 12h | 96 € | 🟢 +8.22 € (+8.6 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 233 € | 🔴 -11.80 € (-5.1 %) | stop-loss |
