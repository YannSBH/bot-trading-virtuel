# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+19.21 %** | -13.64 % | +2.78 % |
| Valeur finale | 1192.09 € | 863.60 € | 1027.85 € |

44 trades · réussite 45 % · gain moyen +1.25 % par trade · chute max 12.4 %
Signaux repérés au total (avant filtre de probabilité) : 506

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 19 | 21 % | -93.01 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 25 | 64 % | +286.96 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -9.30 % | +36.77 % | 19 | 21 % | 10.3 % |
| Deuxième moitié | +34.16 % | -35.99 % | 25 | 64 % | 8.2 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 19 | 21 % | -93.01 € |
| Paris à la baisse | 25 | 64 % | +286.96 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 442 € | 🔴 -4.14 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 407 € | 🔴 -4.79 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 354 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 411 € | 🟢 +47.96 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 212 € | 🟢 +12.91 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 443 € | 🟢 +36.93 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 412 € | 🟢 +37.76 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 218 € | 🔴 -5.65 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 228 € | 🔴 -10.78 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 458 € | 🔴 -25.52 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 246 € | 🟢 +23.23 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 382 € | 🟢 +35.98 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 392 € | 🟢 +28.20 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 385 € | 🟢 +9.71 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 345 € | 🟢 +31.79 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 255 € | 🟢 +19.40 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 265 € | 🟢 +20.92 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 119 € | 🟢 +10.47 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 179 € | 🟢 +9.67 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 257 € | 🔴 -14.76 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 147 € | 🟢 +10.24 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 249 € | 🟢 +19.82 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 247 € | 🟢 +14.60 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 162 € | 🔴 -5.29 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 249 € | 🔴 -11.66 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 254 € | 🔴 -0.77 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 154 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 110 € | 🔴 -6.17 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 239 € | 🔴 -6.68 € (-2.8 %) | stop-loss |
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
