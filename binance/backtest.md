# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+21.51 %** | -14.60 % | +3.46 % |
| Valeur finale | 1215.08 € | 854.03 € | 1034.55 € |

43 trades · réussite 44 % · gain moyen +1.41 % par trade · chute max 13.3 %
Signaux repérés au total (avant filtre de probabilité) : 499

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 11 | 27 % | -42.92 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 32 | 50 % | +244.02 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -4.29 % | +32.76 % | 11 | 27 % | 5.7 % |
| Deuxième moitié | +28.08 % | -34.64 % | 32 | 50 % | 13.4 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 11 | 27 % | -42.92 € |
| Paris à la baisse | 32 | 50 % | +244.02 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| OR | Tendance ↓ | 27/12 16h | 27/12 20h | 201 € | 🔴 -2.10 € (-1.1 %) | stop-loss |
| OR | Tendance ↓ | 17/12 08h | 27/12 08h | 400 € | 🔴 -2.50 € (-0.6 %) | durée max |
| ADA | Tendance ↓ | 22/12 20h | 24/12 04h | 258 € | 🔴 -11.15 € (-4.3 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 583 € | 🔴 -24.83 € (-4.3 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 605 € | 🔴 -28.46 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 500 € | 🔴 -4.69 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 378 € | 🔴 -4.45 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 400 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 462 € | 🟢 +53.98 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 177 € | 🟢 +10.76 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 495 € | 🟢 +41.23 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 460 € | 🟢 +42.14 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 181 € | 🔴 -4.70 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 190 € | 🔴 -8.98 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 513 € | 🔴 -28.56 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 213 € | 🟢 +20.13 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 427 € | 🟢 +40.27 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 439 € | 🟢 +31.59 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 430 € | 🟢 +10.86 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 384 € | 🟢 +35.44 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 253 € | 🟢 +19.29 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 293 € | 🟢 +23.10 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 138 € | 🟢 +12.15 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 281 € | 🟢 +15.19 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 269 € | 🔴 -15.46 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 253 € | 🟢 +17.64 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 269 € | 🟢 +21.44 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 267 € | 🟢 +15.79 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 137 € | 🔴 -4.49 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 269 € | 🔴 -12.61 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 275 € | 🔴 -10.22 € (-3.7 %) | stop-loss |
| OR | Tendance ↓ | 26/10 16h | 27/10 08h | 273 € | 🔴 -3.74 € (-1.4 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 290 € | 🔴 -8.68 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 263 € | 🔴 -12.86 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 202 € | 🟢 +6.26 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 276 € | 🔴 -2.92 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 300 € | 🔴 -14.57 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 250 € | 🔴 -6.28 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 290 € | 🟢 +14.14 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 295 € | 🔴 -9.38 € (-3.2 %) | cassure ratée |
