# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.06 %** | -38.24 % | -22.65 % |
| Valeur finale | 929.41 € | 617.64 € | 773.52 € |

42 trades · réussite 36 % · gain moyen -0.72 % par trade · chute max 16.7 %
Signaux repérés au total (avant filtre de probabilité) : 336

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 39 | 38 % | -37.78 € |
| Cassure ↓ | 3 | 0 % | -30.41 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.43 % | -26.15 % | 17 | 29 % | 11.4 % |
| Deuxième moitié | -2.12 % | -16.62 % | 22 | 41 % | 16.6 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 42 | 36 % | -68.19 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 339 € | 🔴 -19.61 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 351 € | 🔴 -13.01 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 362 € | 🔴 -16.49 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 372 € | 🔴 -18.61 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 382 € | 🟢 +3.64 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 291 € | 🔴 -17.26 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 342 € | 🔴 -1.97 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 286 € | 🔴 -0.80 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 367 € | 🟢 +19.78 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 391 € | 🔴 -23.23 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 372 € | 🔴 -26.76 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 49 € | 🔴 -3.14 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 53 € | 🔴 -3.81 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 368 € | 🔴 -25.55 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 374 € | 🔴 -20.03 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 282 € | 🟢 +22.39 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 386 € | 🟢 +33.93 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 377 € | 🔴 -3.01 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 431 € | 🔴 -25.12 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 241 € | 🟢 +20.84 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 385 € | 🟢 +34.80 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 382 € | 🟢 +7.15 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 315 € | 🟢 +31.76 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 261 € | 🟢 +15.50 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 261 € | 🟢 +19.10 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 186 € | 🟢 +9.52 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 243 € | 🔴 -15.67 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 228 € | 🟢 +11.29 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 242 € | 🟢 +20.29 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 242 € | 🟢 +17.49 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 182 € | 🔴 -6.31 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 259 € | 🔴 -7.45 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 257 € | 🔴 -13.49 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 266 € | 🔴 -10.88 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 266 € | 🔴 -4.24 € (-1.6 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 301 € | 🟢 +0.45 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 281 € | 🔴 -13.03 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 281 € | 🔴 -11.71 € (-4.2 %) | stop-loss |
| XRP | Tendance ↓ | 19/10 04h | 21/10 00h | 106 € | 🔴 -4.53 € (-4.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 99 € | 🔴 -5.25 € (-5.3 %) | stop-loss |
