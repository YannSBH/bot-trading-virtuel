# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+10.28 %** | -30.30 % | -10.01 % |
| Valeur finale | 1102.82 € | 697.04 € | 899.93 € |

27 trades · réussite 52 % · gain moyen +1.41 % par trade · chute max 9.0 %
Signaux repérés au total (avant filtre de probabilité) : 315

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 10 | 40 % | -15.87 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 17 | 59 % | +118.70 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 391 € | 🔴 -20.98 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 271 € | 🟢 +21.46 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 404 € | 🟢 +35.54 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 395 € | 🔴 -3.15 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 452 € | 🔴 -26.34 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 227 € | 🟢 +19.67 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 404 € | 🟢 +36.55 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 401 € | 🟢 +7.51 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 330 € | 🟢 +33.27 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 273 € | 🟢 +16.19 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 273 € | 🟢 +19.96 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 276 € | 🟢 +11.19 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 252 € | 🔴 -16.29 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 258 € | 🟢 +12.76 € (+4.9 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 143 € | 🔴 -4.98 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 293 € | 🔴 -8.42 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 290 € | 🔴 -15.24 € (-5.3 %) | stop-loss |
| AVAX | Tendance | 02/10 20h | 08/10 08h | 266 € | 🔴 -17.24 € (-6.5 %) | stop-loss |
| SOL | Tendance | 29/09 00h | 07/10 20h | 308 € | 🔴 -8.15 € (-2.6 %) | fin de tendance |
| XRP | Tendance | 06/10 04h | 06/10 20h | 141 € | 🔴 -4.61 € (-3.3 %) | stop-loss |
| ETH | Tendance | 02/10 20h | 06/10 20h | 309 € | 🔴 -9.99 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 06/10 04h | 97 € | 🟢 +10.98 € (+11.3 %) | objectif |
| DOT | Tendance | 02/10 00h | 02/10 12h | 261 € | 🔴 -17.90 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 296 € | 🟢 +11.51 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 308 € | 🟢 +9.79 € (+3.2 %) | objectif |
| LINK | Tendance | 28/09 04h | 28/09 12h | 292 € | 🟢 +24.95 € (+8.6 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 301 € | 🔴 -15.21 € (-5.1 %) | stop-loss |
