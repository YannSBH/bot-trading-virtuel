# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+14.89 %** | -12.82 % | +1.04 % |
| Valeur finale | 1148.93 € | 871.81 € | 1010.37 € |

44 trades · réussite 43 % · gain moyen +0.88 % par trade · chute max 12.9 %
Signaux repérés au total (avant filtre de probabilité) : 511

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 19 | 21 % | -98.33 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 25 | 60 % | +243.92 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -9.83 % | +32.02 % | 19 | 21 % | 10.9 % |
| Deuxième moitié | +29.70 % | -33.20 % | 25 | 60 % | 8.7 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 19 | 21 % | -98.33 € |
| Paris à la baisse | 25 | 60 % | +243.92 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 513 € | 🔴 -24.14 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 424 € | 🔴 -3.97 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 415 € | 🔴 -4.88 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 340 € | 🔴 -0.03 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 395 € | 🟢 +46.11 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 222 € | 🟢 +13.54 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 427 € | 🟢 +35.61 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 397 € | 🟢 +36.40 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 228 € | 🔴 -5.92 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 239 € | 🔴 -11.30 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 441 € | 🔴 -24.59 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 255 € | 🟢 +24.12 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 368 € | 🟢 +34.65 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 378 € | 🟢 +27.15 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 371 € | 🟢 +9.35 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 333 € | 🟢 +30.69 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 244 € | 🟢 +18.59 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 254 € | 🟢 +19.99 € (+7.9 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 163 € | 🟢 +7.81 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 244 € | 🟢 +11.65 € (+4.8 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 244 € | 🔴 -14.01 € (-5.8 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 246 € | 🟢 +19.59 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 244 € | 🟢 +14.43 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 165 € | 🔴 -5.40 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 246 € | 🔴 -11.52 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 254 € | 🔴 -0.77 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 213 € | 🟢 +0.14 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 198 € | 🔴 -11.08 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 255 € | 🔴 -7.13 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 268 € | 🔴 -8.01 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 244 € | 🔴 -11.94 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 252 € | 🟢 +7.81 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 271 € | 🔴 -2.87 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 276 € | 🔴 -13.38 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 229 € | 🔴 -5.77 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 266 € | 🟢 +13.00 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 271 € | 🔴 -8.62 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 271 € | 🔴 -15.02 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 283 € | 🔴 -8.69 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 276 € | 🟢 +15.80 € (+5.7 %) | objectif |
