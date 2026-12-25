# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+13.74 %** | -12.15 % | +0.79 % |
| Valeur finale | 1137.40 € | 878.49 € | 1007.95 € |

47 trades · réussite 43 % · gain moyen +0.89 % par trade · chute max 12.3 %
Signaux repérés au total (avant filtre de probabilité) : 511

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 19 | 21 % | -92.49 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 28 | 57 % | +237.69 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -9.25 % | +31.34 % | 19 | 21 % | 10.2 % |
| Deuxième moitié | +27.84 % | -32.30 % | 28 | 57 % | 12.3 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 19 | 21 % | -92.49 € |
| Paris à la baisse | 28 | 57 % | +237.69 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| ADA | Tendance ↓ | 22/12 20h | 24/12 04h | 292 € | 🔴 -12.63 € (-4.3 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 527 € | 🔴 -22.43 € (-4.3 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 545 € | 🔴 -25.66 € (-4.7 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 18/12 08h | 450 € | 🔴 -4.23 € (-0.9 %) | durée max |
| ADA | Tendance ↓ | 08/12 08h | 18/12 04h | 403 € | 🔴 -4.74 € (-1.2 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 361 € | 🔴 -0.04 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 419 € | 🟢 +48.88 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 207 € | 🟢 +12.59 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 451 € | 🟢 +37.60 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 419 € | 🟢 +38.43 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 212 € | 🔴 -5.51 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 223 € | 🔴 -10.51 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 467 € | 🔴 -25.99 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 241 € | 🟢 +22.77 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 389 € | 🟢 +36.64 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 399 € | 🟢 +28.72 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 392 € | 🟢 +9.89 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 351 € | 🟢 +32.35 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 257 € | 🟢 +19.58 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 268 € | 🟢 +21.13 € (+7.9 %) | objectif |
| SOL | Tendance ↓ | 05/11 08h | 12/11 20h | 150 € | 🟢 +13.19 € (+8.8 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 225 € | 🟢 +12.20 € (+5.4 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 260 € | 🔴 -14.93 € (-5.8 %) | stop-loss |
| DOT | Tendance ↓ | 05/11 00h | 08/11 16h | 185 € | 🟢 +12.88 € (+7.0 %) | objectif |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 249 € | 🟢 +19.84 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 247 € | 🟢 +14.62 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 161 € | 🔴 -5.28 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 249 € | 🔴 -11.67 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 254 € | 🔴 -0.77 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 148 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 106 € | 🔴 -5.92 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 229 € | 🔴 -6.41 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 268 € | 🔴 -8.01 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 244 € | 🔴 -11.94 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 252 € | 🟢 +7.81 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 271 € | 🔴 -2.87 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 276 € | 🔴 -13.38 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 229 € | 🔴 -5.77 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 266 € | 🟢 +13.00 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 271 € | 🔴 -8.62 € (-3.2 %) | cassure ratée |
