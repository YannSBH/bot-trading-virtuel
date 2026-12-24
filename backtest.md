# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-4.56 %** | -39.83 % | -22.19 % |
| Valeur finale | 954.44 € | 601.75 € | 778.10 € |

40 trades · réussite 38 % · gain moyen -0.55 % par trade · chute max 14.7 %
Signaux repérés au total (avant filtre de probabilité) : 345

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 4 | 0 % | -42.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 36 | 42 % | -3.41 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -5.84 % | -22.88 % | 15 | 27 % | 11.4 % |
| Deuxième moitié | +0.32 % | -22.28 % | 21 | 43 % | 14.5 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 4 | 0 % | -42.13 € |
| Paris à la baisse | 36 | 42 % | -3.41 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 353 € | 🔴 -13.09 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 364 € | 🔴 -16.60 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 375 € | 🔴 -18.73 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 384 € | 🟢 +3.66 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 290 € | 🔴 -17.19 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 344 € | 🔴 -1.98 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 288 € | 🔴 -0.80 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 367 € | 🟢 +19.75 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 390 € | 🔴 -23.20 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 374 € | 🔴 -26.92 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 46 € | 🔴 -2.97 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 50 € | 🔴 -3.60 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 370 € | 🔴 -25.70 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 376 € | 🔴 -20.15 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 281 € | 🟢 +22.27 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 388 € | 🟢 +34.14 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 379 € | 🔴 -3.03 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 434 € | 🔴 -25.28 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 239 € | 🟢 +20.69 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 387 € | 🟢 +35.02 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 384 € | 🟢 +7.20 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 317 € | 🟢 +31.96 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 263 € | 🟢 +15.60 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 263 € | 🟢 +19.22 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 184 € | 🟢 +9.44 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 244 € | 🔴 -15.77 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 230 € | 🟢 +11.36 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 244 € | 🟢 +20.41 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 244 € | 🟢 +17.59 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 180 € | 🔴 -6.25 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 260 € | 🔴 -7.49 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 258 € | 🔴 -13.57 € (-5.3 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 276 € | 🟢 +0.41 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 275 € | 🔴 -12.72 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 275 € | 🔴 -11.43 € (-4.2 %) | stop-loss |
| XRP | Tendance ↓ | 19/10 04h | 21/10 00h | 132 € | 🔴 -5.66 € (-4.3 %) | stop-loss |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 122 € | 🔴 -5.22 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 276 € | 🔴 -16.91 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -10.30 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -9.70 € (-3.2 %) | stop-loss |
