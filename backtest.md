# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+4.22 %** | -27.20 % |
| Valeur finale | 1042.20 € | 728.02 € |

41 trades · réussite 49 % · gain moyen +0.22 % par trade · chute max 11.4 %
Signaux repérés au total (avant filtre de probabilité) : 354

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 16 | 56 % | -4.30 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.11 € |
| Tendance ↓ | 17 | 53 % | +24.69 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 383 € | 🔴 -10.73 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 396 € | 🔴 -16.85 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 301 € | 🟢 +1.79 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 346 € | 🟢 +13.24 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 354 € | 🟢 +9.31 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 395 € | 🔴 -23.01 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 263 € | 🟢 +22.73 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 352 € | 🟢 +31.79 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 349 € | 🟢 +6.54 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 135 € | 🔴 -6.21 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 270 € | 🔴 -6.34 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 268 € | 🟢 +15.90 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 268 € | 🟢 +19.61 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 129 € | 🟢 +5.22 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 273 € | 🔴 -2.90 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 247 € | 🔴 -15.96 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 281 € | 🔴 -12.85 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 267 € | 🔴 -5.83 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 131 € | 🔴 -4.54 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 303 € | 🔴 -8.73 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 300 € | 🔴 -15.79 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 303 € | 🔴 -1.26 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 304 € | 🔴 -1.76 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 298 € | 🟢 +8.80 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 298 € | 🟢 +0.41 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 02/10 20h | 07/10 20h | 273 € | 🟢 +0.83 € (+0.3 %) | durée max |
| DOT | Tendance | 04/10 04h | 06/10 20h | 118 € | 🔴 -7.04 € (-5.9 %) | stop-loss |
| XRP | Tendance | 04/10 00h | 06/10 20h | 319 € | 🔴 -11.05 € (-3.5 %) | stop-loss |
| LINK | Tendance | 03/10 16h | 06/10 20h | 319 € | 🔴 -16.28 € (-5.1 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 68 € | 🔴 -1.51 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 322 € | 🟢 +5.07 € (+1.6 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 320 € | 🟢 +1.10 € (+0.3 %) | durée max |
| DOT | Tendance | 02/10 00h | 02/10 12h | 273 € | 🔴 -18.71 € (-6.9 %) | stop-loss |
| BTC | Tendance | 29/09 00h | 02/10 00h | 322 € | 🟢 +10.23 € (+3.2 %) | objectif |
| DOGE | Tendance | 24/09 00h | 29/09 00h | 101 € | 🟢 +0.03 € (+0.0 %) | durée max |
| LINK | Tendance | 28/09 04h | 28/09 12h | 305 € | 🟢 +26.07 € (+8.6 %) | objectif |
| ADA | Tendance | 23/09 12h | 28/09 12h | 96 € | 🟢 +1.45 € (+1.5 %) | durée max |
| ETH | Tendance | 23/09 12h | 28/09 12h | 190 € | 🔴 -1.41 € (-0.7 %) | durée max |
| XRP | Tendance | 27/09 00h | 28/09 00h | 323 € | 🔴 -16.33 € (-5.1 %) | stop-loss |
| DOT | Tendance | 24/09 00h | 26/09 08h | 102 € | 🟢 +11.71 € (+11.5 %) | objectif |
