# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-0.88 %** | -40.34 % | -20.61 % |
| Valeur finale | 991.17 € | 596.56 € | 793.87 € |

36 trades · réussite 36 % · gain moyen -0.43 % par trade · chute max 11.9 %
Signaux repérés au total (avant filtre de probabilité) : 348

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 4 | 0 % | -42.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 28 | 46 % | +69.75 € |
| Cassure ↓ | 4 | 0 % | -34.93 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -7.74 % | -21.15 % | 11 | 0 % | 11.9 % |
| Deuxième moitié | +5.58 % | -24.54 % | 20 | 50 % | 10.5 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 4 | 0 % | -42.13 € |
| Paris à la baisse | 32 | 41 % | +34.82 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 292 € | 🔴 -17.33 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 340 € | 🔴 -1.96 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 284 € | 🔴 -0.79 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 368 € | 🟢 +19.80 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 391 € | 🔴 -23.26 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 370 € | 🔴 -26.61 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 52 € | 🔴 -3.31 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 56 € | 🔴 -4.01 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 366 € | 🔴 -25.40 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 371 € | 🔴 -19.91 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 284 € | 🟢 +22.51 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 384 € | 🟢 +33.73 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 374 € | 🔴 -2.99 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 428 € | 🔴 -24.96 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 242 € | 🟢 +20.99 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 382 € | 🟢 +34.57 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 379 € | 🟢 +7.10 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 313 € | 🟢 +31.57 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 259 € | 🟢 +15.40 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 259 € | 🟢 +18.99 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 187 € | 🟢 +9.60 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 241 € | 🔴 -15.57 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 227 € | 🟢 +11.22 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 241 € | 🟢 +20.17 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 241 € | 🟢 +17.38 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 184 € | 🔴 -6.37 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 257 € | 🔴 -7.40 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 255 € | 🔴 -13.41 € (-5.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 160 € | 🔴 -8.50 € (-5.3 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 202 € | 🔴 -8.83 € (-4.4 %) | stop-loss |
| DOGE | Cassure ↓ | 18/10 12h | 18/10 16h | 184 € | 🔴 -8.65 € (-4.7 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 223 € | 🔴 -8.95 € (-4.0 %) | stop-loss |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 122 € | 🔴 -5.22 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 276 € | 🔴 -16.91 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -10.30 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -9.70 € (-3.2 %) | stop-loss |
