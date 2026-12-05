# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+11.26 %** | -23.30 % |
| Valeur finale | 1112.60 € | 766.98 € |

63 trades · réussite 48 % · gain moyen +0.61 % par trade · chute max 12.6 %
Signaux repérés au total (avant filtre de probabilité) : 566

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -63.33 € |
| Rebond | 15 | 47 % | -25.10 € |
| Tendance ↓ | 27 | 63 % | +201.04 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 356 € | 🟢 +41.54 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 312 € | 🔴 -23.65 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 394 € | 🟢 +24.02 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 230 € | 🟢 +15.91 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 404 € | 🟢 +24.45 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 407 € | 🔴 -10.56 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 420 € | 🔴 -16.69 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 249 € | 🔴 -3.95 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 413 € | 🟢 +3.70 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 384 € | 🟢 +11.20 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 425 € | 🔴 -23.70 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 132 € | 🟢 +4.52 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 326 € | 🔴 -0.22 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 275 € | 🟢 +13.27 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 305 € | 🟢 +14.63 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 46 € | 🔴 -2.69 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 276 € | 🟢 +26.11 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 335 € | 🟢 +31.55 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 345 € | 🟢 +24.79 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 338 € | 🟢 +8.96 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 207 € | 🟢 +0.91 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 204 € | 🟢 +3.63 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 207 € | 🟢 +3.24 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 290 € | 🔴 -0.55 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 345 € | 🔴 -17.54 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 251 € | 🟢 +23.12 € (+9.2 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 324 € | 🔴 -14.77 € (-4.6 %) | stop-loss |
| ADA | Tendance ↓ | 11/11 16h | 14/11 08h | 174 € | 🟢 +13.52 € (+7.8 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 176 € | 🟢 +13.38 € (+7.6 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 247 € | 🟢 +11.84 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 244 € | 🟢 +11.63 € (+4.8 %) | objectif |
| ETH | Rebond | 08/11 20h | 10/11 08h | 250 € | 🔴 -11.56 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 06/11 12h | 250 € | 🟢 +6.46 € (+2.6 %) | durée max |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 248 € | 🟢 +14.65 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 161 € | 🔴 -5.26 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 250 € | 🔴 -11.70 € (-4.7 %) | stop-loss |
| OR | Rebond | 23/10 00h | 25/10 00h | 249 € | 🔴 -2.33 € (-0.9 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 245 € | 🟢 +8.01 € (+3.3 %) | rebond atteint |
| BTC | Cassure | 01/10 20h | 06/10 12h | 257 € | 🔴 -0.77 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 165 € | 🟢 +0.11 € (+0.1 %) | cassure ratée |
