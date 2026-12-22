# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-2.27 %** | -41.16 % | -21.71 % |
| Valeur finale | 977.33 € | 588.42 € | 782.88 € |

40 trades · réussite 38 % · gain moyen -0.43 % par trade · chute max 13.7 %
Signaux repérés au total (avant filtre de probabilité) : 348

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 4 | 0 % | -42.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 33 | 45 % | +41.58 € |
| Cassure ↓ | 3 | 0 % | -26.25 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -8.05 % | -19.29 % | 16 | 19 % | 13.7 % |
| Deuxième moitié | +6.38 % | -27.38 % | 20 | 50 % | 10.8 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 4 | 0 % | -42.13 € |
| Paris à la baisse | 36 | 42 % | +15.33 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 293 € | 🔴 -17.42 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 326 € | 🔴 -1.87 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 273 € | 🔴 -0.76 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 12/12 12h | 16/12 08h | 20 € | 🟢 +1.21 € (+6.0 %) | objectif |
| DOGE | Tendance ↓ | 14/12 00h | 15/12 00h | 352 € | 🟢 +20.74 € (+5.9 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 374 € | 🔴 -22.25 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 354 € | 🔴 -25.51 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 70 € | 🔴 -4.48 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 75 € | 🔴 -5.44 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 351 € | 🔴 -24.35 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 356 € | 🔴 -19.06 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 294 € | 🟢 +23.29 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 367 € | 🟢 +32.28 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 358 € | 🔴 -2.86 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 410 € | 🔴 -23.87 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 254 € | 🟢 +21.98 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 365 € | 🟢 +33.02 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 362 € | 🟢 +6.79 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 300 € | 🟢 +30.22 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 248 € | 🟢 +14.73 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 248 € | 🟢 +18.16 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 198 € | 🟢 +10.15 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 231 € | 🔴 -14.89 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 217 € | 🟢 +10.75 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 231 € | 🟢 +19.32 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 231 € | 🟢 +16.65 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 195 € | 🔴 -6.76 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 246 € | 🔴 -7.09 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 244 € | 🔴 -12.85 € (-5.3 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 276 € | 🟢 +0.41 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 260 € | 🔴 -12.04 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 260 € | 🔴 -10.81 € (-4.2 %) | stop-loss |
| XRP | Tendance ↓ | 19/10 04h | 21/10 00h | 136 € | 🔴 -5.81 € (-4.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 160 € | 🔴 -8.49 € (-5.3 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 202 € | 🔴 -8.82 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 223 € | 🔴 -8.94 € (-4.0 %) | stop-loss |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 122 € | 🔴 -5.22 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 276 € | 🔴 -16.91 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -10.30 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 301 € | 🔴 -9.70 € (-3.2 %) | stop-loss |
