# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.41 %** | -41.65 % | -24.53 % |
| Valeur finale | 925.91 € | 583.49 € | 754.70 € |

44 trades · réussite 36 % · gain moyen -0.61 % par trade · chute max 15.4 %
Signaux repérés au total (avant filtre de probabilité) : 349

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 4 | 0 % | -42.13 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 37 | 43 % | +11.37 € |
| Cassure ↓ | 3 | 0 % | -30.04 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -9.62 % | -24.47 % | 19 | 21 % | 15.4 % |
| Deuxième moitié | +4.27 % | -23.13 % | 21 | 52 % | 13.1 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 4 | 0 % | -42.13 € |
| Paris à la baisse | 40 | 40 % | -18.67 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 341 € | 🔴 -17.02 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 15/12 08h | 22/12 04h | 357 € | 🟢 +2.49 € (+0.7 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 302 € | 🔴 -17.91 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 314 € | 🔴 -1.80 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 263 € | 🔴 -0.73 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 12/12 12h | 16/12 08h | 38 € | 🟢 +2.26 € (+6.0 %) | objectif |
| DOGE | Tendance ↓ | 14/12 00h | 15/12 00h | 338 € | 🟢 +19.90 € (+5.9 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 359 € | 🔴 -21.36 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 341 € | 🔴 -24.55 € (-7.2 %) | stop-loss |
| DOT | Tendance ↓ | 11/12 00h | 11/12 08h | 86 € | 🔴 -5.48 € (-6.4 %) | stop-loss |
| LTC | Tendance ↓ | 08/12 08h | 11/12 00h | 92 € | 🔴 -6.66 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 338 € | 🔴 -23.43 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 342 € | 🔴 -18.32 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 302 € | 🟢 +23.94 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 353 € | 🟢 +31.02 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 344 € | 🔴 -2.75 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 393 € | 🔴 -22.91 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 263 € | 🟢 +22.81 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 350 € | 🟢 +31.66 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 348 € | 🟢 +6.51 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 288 € | 🟢 +29.05 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 238 € | 🟢 +14.15 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 238 € | 🟢 +17.44 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 207 € | 🟢 +10.61 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 221 € | 🔴 -14.29 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 209 € | 🟢 +10.34 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 222 € | 🟢 +18.57 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 222 € | 🟢 +16.01 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 205 € | 🔴 -7.10 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 237 € | 🔴 -6.82 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 235 € | 🔴 -12.36 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 244 € | 🔴 -9.95 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 243 € | 🔴 -3.87 € (-1.6 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 276 € | 🟢 +0.41 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 258 € | 🔴 -11.94 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 258 € | 🔴 -10.72 € (-4.2 %) | stop-loss |
| XRP | Tendance ↓ | 19/10 04h | 21/10 00h | 136 € | 🔴 -5.83 € (-4.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 131 € | 🔴 -6.96 € (-5.3 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 275 € | 🔴 -12.04 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 275 € | 🔴 -11.04 € (-4.0 %) | stop-loss |
