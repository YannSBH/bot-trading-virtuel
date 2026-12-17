# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+14.20 %** | -15.50 % | -0.65 % |
| Valeur finale | 1141.98 € | 845.04 € | 993.51 € |

43 trades · réussite 47 % · gain moyen +1.03 % par trade · chute max 13.8 %
Signaux repérés au total (avant filtre de probabilité) : 514

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 19 | 21 % | -99.81 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 24 | 67 % | +268.93 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 334 € | 🔴 -0.03 € (-0.0 %) | durée max |
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 389 € | 🟢 +45.40 € (+11.7 %) | objectif |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 226 € | 🟢 +13.78 € (+6.1 %) | objectif |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 421 € | 🟢 +35.09 € (+8.3 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 392 € | 🟢 +35.88 € (+9.2 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 232 € | 🔴 -6.02 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 23/11 20h | 29/11 12h | 244 € | 🔴 -11.50 € (-4.7 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 435 € | 🔴 -24.23 € (-5.6 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 259 € | 🟢 +24.46 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 362 € | 🟢 +34.14 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 372 € | 🟢 +26.75 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 365 € | 🟢 +9.22 € (+2.5 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 328 € | 🟢 +30.26 € (+9.2 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 241 € | 🟢 +18.33 € (+7.6 %) | objectif |
| ADA | Tendance ↓ | 09/11 12h | 14/11 08h | 250 € | 🟢 +19.71 € (+7.9 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 167 € | 🟢 +8.00 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 241 € | 🟢 +11.48 € (+4.8 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 240 € | 🔴 -13.81 € (-5.8 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 08/11 16h | 243 € | 🟢 +19.32 € (+8.0 %) | objectif |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 241 € | 🟢 +14.24 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 169 € | 🔴 -5.53 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 243 € | 🔴 -11.37 € (-4.7 %) | stop-loss |
| BTC | Cassure | 01/10 20h | 06/10 12h | 252 € | 🔴 -0.76 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 176 € | 🟢 +0.12 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 235 € | 🔴 -13.18 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 253 € | 🔴 -7.07 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 266 € | 🔴 -7.94 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 242 € | 🔴 -11.83 € (-4.9 %) | cassure ratée |
| LINK | Cassure | 24/09 12h | 28/09 00h | 250 € | 🟢 +7.74 € (+3.1 %) | cassure ratée |
| SOL | Cassure | 25/09 04h | 27/09 20h | 269 € | 🔴 -2.84 € (-1.1 %) | cassure ratée |
| LINK | Cassure | 21/09 16h | 23/09 08h | 273 € | 🔴 -13.25 € (-4.8 %) | stop-loss |
| DOT | Cassure | 21/09 04h | 23/09 04h | 227 € | 🔴 -5.71 € (-2.5 %) | cassure ratée |
| LTC | Cassure | 17/09 20h | 18/09 16h | 264 € | 🟢 +12.88 € (+4.9 %) | objectif |
| LTC | Cassure | 13/09 12h | 14/09 16h | 269 € | 🔴 -8.54 € (-3.2 %) | cassure ratée |
| ADA | Cassure | 08/09 08h | 08/09 20h | 269 € | 🔴 -14.88 € (-5.5 %) | stop-loss |
| SOL | Cassure | 05/09 20h | 07/09 08h | 280 € | 🔴 -8.60 € (-3.1 %) | cassure ratée |
| LTC | Cassure | 04/09 20h | 06/09 20h | 273 € | 🟢 +15.65 € (+5.7 %) | objectif |
| DOGE | Cassure | 03/09 08h | 04/09 08h | 103 € | 🔴 -4.31 € (-4.2 %) | stop-loss |
| ADA | Cassure | 03/09 08h | 04/09 08h | 298 € | 🔴 -14.89 € (-5.0 %) | stop-loss |
| XRP | Cassure | 03/09 08h | 04/09 08h | 298 € | 🔴 -13.86 € (-4.7 %) | stop-loss |
