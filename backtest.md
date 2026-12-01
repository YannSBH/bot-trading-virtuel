# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-2.33 %** | -22.70 % |
| Valeur finale | 976.68 € | 772.95 € |

35 trades · réussite 49 % · gain moyen +0.19 % par trade · chute max 8.2 %
Signaux repérés au total (avant filtre de probabilité) : 361

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 8 | 50 % | -26.77 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.34 € |
| Tendance ↓ | 19 | 58 % | +45.41 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 381 € | 🔴 -10.69 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 394 € | 🔴 -16.78 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 302 € | 🟢 +1.80 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 344 € | 🟢 +13.19 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 353 € | 🟢 +9.27 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 393 € | 🔴 -22.91 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 264 € | 🟢 +22.81 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 350 € | 🟢 +31.65 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 348 € | 🟢 +6.51 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 136 € | 🔴 -6.27 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 269 € | 🔴 -6.31 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 267 € | 🟢 +15.84 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 267 € | 🟢 +19.52 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 130 € | 🟢 +5.28 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 272 € | 🔴 -2.89 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 246 € | 🔴 -15.89 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 280 € | 🔴 -12.79 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 120 € | 🟢 +10.05 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 136 € | 🟢 +9.85 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 255 € | 🔴 -5.57 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 147 € | 🔴 -5.10 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 290 € | 🔴 -8.33 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 287 € | 🔴 -15.09 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 289 € | 🔴 -1.20 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 290 € | 🔴 -1.68 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 285 € | 🟢 +8.40 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 285 € | 🟢 +0.40 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 110 € | 🔴 -4.69 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 285 € | 🔴 -17.46 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 311 € | 🔴 -10.64 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 311 € | 🔴 -10.02 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 93 € | 🟢 +1.90 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 176 € | 🟢 +3.67 € (+2.1 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 148 € | 🟢 +0.51 € (+0.3 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 301 € | 🟢 +9.96 € (+3.3 %) | objectif |
