# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+12.52 %** | -32.71 % | -10.09 % |
| Valeur finale | 1125.23 € | 672.91 € | 899.07 € |

26 trades · réussite 54 % · gain moyen +1.65 % par trade · chute max 9.1 %
Signaux repérés au total (avant filtre de probabilité) : 311

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 9 | 44 % | -1.95 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 17 | 59 % | +120.06 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 403 € | 🔴 -21.60 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 263 € | 🟢 +20.84 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 416 € | 🟢 +36.59 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 406 € | 🔴 -3.25 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 466 € | 🔴 -27.14 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 218 € | 🟢 +18.88 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 417 € | 🟢 +37.68 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 413 € | 🟢 +7.74 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 340 € | 🟢 +34.25 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 280 € | 🟢 +16.65 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 280 € | 🟢 +20.53 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 284 € | 🟢 +11.51 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 260 € | 🔴 -16.77 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 265 € | 🟢 +13.12 € (+4.9 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 133 € | 🔴 -4.63 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 301 € | 🔴 -8.66 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 298 € | 🔴 -15.68 € (-5.3 %) | stop-loss |
| AVAX | Tendance | 02/10 20h | 08/10 08h | 274 € | 🔴 -17.79 € (-6.5 %) | stop-loss |
| SOL | Tendance | 29/09 00h | 07/10 20h | 318 € | 🔴 -8.41 € (-2.6 %) | fin de tendance |
| XRP | Tendance | 06/10 04h | 06/10 20h | 127 € | 🔴 -4.16 € (-3.3 %) | stop-loss |
| ETH | Tendance | 02/10 20h | 06/10 20h | 319 € | 🔴 -10.32 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 06/10 04h | 84 € | 🟢 +9.51 € (+11.3 %) | objectif |
| DOT | Tendance | 02/10 00h | 02/10 12h | 269 € | 🔴 -18.48 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 305 € | 🟢 +11.87 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 318 € | 🟢 +10.10 € (+3.2 %) | objectif |
| LINK | Tendance | 28/09 04h | 28/09 12h | 301 € | 🟢 +25.73 € (+8.6 %) | objectif |
