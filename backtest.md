# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+10.48 %** | -43.78 % | -16.65 % |
| Valeur finale | 1104.79 € | 562.21 € | 833.50 € |

30 trades · réussite 50 % · gain moyen +1.12 % par trade · chute max 10.5 %
Signaux repérés au total (avant filtre de probabilité) : 336

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 7 | 29 % | -8.20 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 23 | 57 % | +77.67 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 357 € | 🟢 +19.19 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 379 € | 🔴 -22.54 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 409 € | 🔴 -29.42 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 405 € | 🔴 -28.08 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 412 € | 🔴 -22.10 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 256 € | 🟢 +20.33 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 426 € | 🟢 +37.43 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 416 € | 🔴 -3.32 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 477 € | 🔴 -27.78 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 211 € | 🟢 +18.22 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 427 € | 🟢 +38.60 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 423 € | 🟢 +7.93 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 347 € | 🟢 +35.03 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 288 € | 🟢 +17.10 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 288 € | 🟢 +21.08 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 05/11 08h | 12/11 20h | 177 € | 🟢 +9.08 € (+5.1 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 268 € | 🔴 -17.31 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 262 € | 🟢 +12.96 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 121 € | 🟢 +10.15 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 138 € | 🟢 +9.94 € (+7.2 %) | objectif |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 138 € | 🔴 -4.79 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 297 € | 🔴 -8.55 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 294 € | 🔴 -15.48 € (-5.3 %) | stop-loss |
| AVAX | Tendance | 07/10 00h | 08/10 00h | 210 € | 🔴 -10.87 € (-5.2 %) | stop-loss |
| SOL | Tendance | 29/09 16h | 07/10 20h | 299 € | 🔴 -7.20 € (-2.4 %) | fin de tendance |
| DOT | Tendance | 29/09 20h | 07/10 04h | 100 € | 🔴 -6.96 € (-7.0 %) | fin de tendance |
| ETH | Tendance | 29/09 12h | 07/10 04h | 301 € | 🔴 -10.35 € (-3.4 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 332 € | 🔴 -11.36 € (-3.4 %) | stop-loss |
| ADA | Tendance | 02/10 20h | 05/10 08h | 257 € | 🟢 +28.57 € (+11.1 %) | objectif |
| BTC | Tendance | 29/09 12h | 02/10 00h | 301 € | 🟢 +9.97 € (+3.3 %) | objectif |
