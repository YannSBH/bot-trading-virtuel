# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-2.82 %** | -23.30 % |
| Valeur finale | 971.84 € | 766.98 € |

38 trades · réussite 45 % · gain moyen +0.05 % par trade · chute max 9.8 %
Signaux repérés au total (avant filtre de probabilité) : 359

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 11 | 36 % | -40.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.34 € |
| Tendance ↓ | 19 | 58 % | +45.70 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 371 € | 🔴 -10.40 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 384 € | 🔴 -16.33 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 307 € | 🟢 +1.83 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 335 € | 🟢 +12.84 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 344 € | 🟢 +9.02 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 383 € | 🔴 -22.30 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 269 € | 🟢 +23.32 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 340 € | 🟢 +30.78 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 338 € | 🟢 +6.33 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 146 € | 🔴 -6.70 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 262 € | 🔴 -6.15 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 260 € | 🟢 +15.42 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 260 € | 🟢 +19.00 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 140 € | 🟢 +5.65 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 265 € | 🔴 -2.81 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 240 € | 🔴 -15.46 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 272 € | 🔴 -12.44 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 118 € | 🟢 +9.91 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 135 € | 🟢 +9.71 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 248 € | 🔴 -5.42 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 156 € | 🔴 -5.42 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 282 € | 🔴 -8.11 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 279 € | 🔴 -14.67 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 281 € | 🔴 -1.17 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 282 € | 🔴 -1.63 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 277 € | 🟢 +8.18 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 277 € | 🟢 +0.38 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 120 € | 🔴 -5.15 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 278 € | 🔴 -16.99 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 302 € | 🔴 -10.35 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 302 € | 🔴 -9.74 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 139 € | 🔴 -3.08 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 264 € | 🟢 +4.15 € (+1.6 %) | durée max |
| DOT | Tendance | 02/10 00h | 02/10 12h | 254 € | 🔴 -17.47 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 294 € | 🟢 +11.44 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 301 € | 🟢 +9.55 € (+3.2 %) | objectif |
| LINK | Tendance | 28/09 04h | 28/09 12h | 146 € | 🟢 +12.48 € (+8.6 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 296 € | 🔴 -14.97 € (-5.1 %) | stop-loss |
