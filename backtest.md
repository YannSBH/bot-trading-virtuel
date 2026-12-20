# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-4.49 %** | -39.82 % | -22.15 % |
| Valeur finale | 955.09 € | 601.83 € | 778.46 € |

42 trades · réussite 36 % · gain moyen -0.54 % par trade · chute max 15.1 %
Signaux repérés au total (avant filtre de probabilité) : 351

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 4 | 0 % | -42.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 35 | 43 % | +26.00 € |
| Cassure ↓ | 3 | 0 % | -26.25 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -11.33 % | -20.12 % | 16 | 6 % | 15.1 % |
| Deuxième moitié | +5.59 % | -24.83 % | 20 | 50 % | 10.5 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 4 | 0 % | -42.13 € |
| Paris à la baisse | 38 | 39 % | -0.25 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 300 € | 🔴 -17.81 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 316 € | 🔴 -1.82 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 265 € | 🔴 -0.74 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 12/12 12h | 16/12 08h | 34 € | 🟢 +2.05 € (+6.0 %) | objectif |
| DOGE | Tendance ↓ | 14/12 00h | 15/12 00h | 340 € | 🟢 +20.07 € (+5.9 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 362 € | 🔴 -21.53 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 344 € | 🔴 -24.74 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 83 € | 🔴 -5.28 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 89 € | 🔴 -6.42 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 340 € | 🔴 -23.61 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 344 € | 🔴 -18.46 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 300 € | 🟢 +23.81 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 356 € | 🟢 +31.27 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 347 € | 🔴 -2.78 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 396 € | 🔴 -23.10 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 262 € | 🟢 +22.64 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 353 € | 🟢 +31.93 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 351 € | 🟢 +6.56 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 290 € | 🟢 +29.28 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 240 € | 🟢 +14.26 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 240 € | 🟢 +17.58 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 205 € | 🟢 +10.52 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 223 € | 🔴 -14.41 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 211 € | 🟢 +10.42 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 224 € | 🟢 +18.72 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 224 € | 🟢 +16.14 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 203 € | 🔴 -7.03 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 239 € | 🔴 -6.87 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 237 € | 🔴 -12.46 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 246 € | 🔴 -10.03 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 245 € | 🔴 -3.91 € (-1.6 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 276 € | 🟢 +0.41 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 260 € | 🔴 -12.04 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 260 € | 🔴 -10.81 € (-4.2 %) | stop-loss |
| XRP | Tendance ↓ | 19/10 04h | 21/10 00h | 136 € | 🔴 -5.81 € (-4.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 160 € | 🔴 -8.49 € (-5.3 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 202 € | 🔴 -8.82 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 223 € | 🔴 -8.94 € (-4.0 %) | stop-loss |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 122 € | 🔴 -5.22 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 276 € | 🔴 -16.91 € (-6.1 %) | stop-loss |
