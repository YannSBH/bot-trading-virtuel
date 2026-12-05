# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+7.13 %** | -26.37 % |
| Valeur finale | 1071.33 € | 736.28 € |

57 trades · réussite 46 % · gain moyen +0.34 % par trade · chute max 13.2 %
Signaux repérés au total (avant filtre de probabilité) : 568

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -65.09 € |
| Rebond | 15 | 47 % | -23.47 € |
| Tendance ↓ | 21 | 62 % | +159.89 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 331 € | 🟢 +38.61 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 290 € | 🔴 -21.95 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 366 € | 🟢 +22.28 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 250 € | 🟢 +17.32 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 375 € | 🟢 +22.67 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 377 € | 🔴 -9.79 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 389 € | 🔴 -15.45 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 268 € | 🔴 -4.25 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 383 € | 🟢 +3.43 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 356 € | 🟢 +10.39 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 394 € | 🔴 -21.93 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 160 € | 🟢 +5.47 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 302 € | 🔴 -0.20 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 254 € | 🟢 +12.29 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 282 € | 🟢 +13.55 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 43 € | 🔴 -2.52 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 290 € | 🟢 +27.44 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 310 € | 🟢 +29.20 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 319 € | 🟢 +22.93 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 313 € | 🟢 +8.30 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 192 € | 🟢 +0.84 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 189 € | 🟢 +3.36 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 191 € | 🟢 +3.00 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 268 € | 🔴 -0.51 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 319 € | 🔴 -16.24 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 205 € | 🟢 +18.91 € (+9.2 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 317 € | 🔴 -14.44 € (-4.6 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 260 € | 🔴 -12.02 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 06/11 12h | 260 € | 🟢 +6.71 € (+2.6 %) | durée max |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 257 € | 🟢 +15.21 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 149 € | 🔴 -4.88 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 260 € | 🔴 -12.15 € (-4.7 %) | stop-loss |
| OR | Rebond | 23/10 00h | 25/10 00h | 259 € | 🔴 -2.42 € (-0.9 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 254 € | 🟢 +8.32 € (+3.3 %) | rebond atteint |
| BTC | Cassure | 01/10 20h | 06/10 12h | 267 € | 🔴 -0.80 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 153 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
| ADA | Cassure | 02/10 00h | 02/10 12h | 256 € | 🔴 -14.32 € (-5.6 %) | stop-loss |
| ETH | Cassure | 02/10 00h | 02/10 12h | 267 € | 🔴 -7.47 € (-2.8 %) | stop-loss |
| ETH | Cassure | 29/09 04h | 30/09 00h | 281 € | 🔴 -8.41 € (-3.0 %) | stop-loss |
| LINK | Cassure | 28/09 12h | 29/09 20h | 256 € | 🔴 -12.52 € (-4.9 %) | cassure ratée |
