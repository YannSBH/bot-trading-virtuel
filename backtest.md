# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **-3.32 %** | -23.57 % |
| Valeur finale | 966.76 € | 764.30 € |

38 trades · réussite 45 % · gain moyen +0.05 % par trade · chute max 9.5 %
Signaux repérés au total (avant filtre de probabilité) : 361

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 11 | 36 % | -48.93 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.32 € |
| Tendance ↓ | 19 | 58 % | +45.88 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 365 € | 🔴 -10.22 € (-2.8 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 377 € | 🔴 -16.04 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 310 € | 🟢 +1.85 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 329 € | 🟢 +12.62 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 338 € | 🟢 +8.87 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 376 € | 🔴 -21.89 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 273 € | 🟢 +23.65 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 334 € | 🟢 +30.21 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 332 € | 🟢 +6.21 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 151 € | 🔴 -6.97 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 257 € | 🔴 -6.04 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 255 € | 🟢 +15.14 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 255 € | 🟢 +18.66 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 145 € | 🟢 +5.88 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 260 € | 🔴 -2.76 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 235 € | 🔴 -15.18 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 267 € | 🔴 -12.21 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 117 € | 🟢 +9.82 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 133 € | 🟢 +9.62 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 244 € | 🔴 -5.32 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 162 € | 🔴 -5.63 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 276 € | 🔴 -7.96 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 274 € | 🔴 -14.41 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 276 € | 🔴 -1.15 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 277 € | 🔴 -1.60 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 272 € | 🟢 +8.03 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 272 € | 🟢 +0.38 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 127 € | 🔴 -5.44 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 273 € | 🔴 -16.68 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 297 € | 🔴 -10.16 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 297 € | 🔴 -9.57 € (-3.2 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 04/10 00h | 97 € | 🔴 -2.16 € (-2.2 %) | durée max |
| SOL | Tendance | 29/09 00h | 04/10 00h | 153 € | 🟢 +2.40 € (+1.6 %) | durée max |
| DOT | Tendance | 02/10 00h | 02/10 12h | 249 € | 🔴 -17.13 € (-6.9 %) | stop-loss |
| ETH | Tendance | 28/09 08h | 02/10 04h | 120 € | 🟢 +4.68 € (+3.9 %) | objectif |
| BTC | Tendance | 29/09 00h | 02/10 00h | 299 € | 🟢 +9.48 € (+3.2 %) | objectif |
| LINK | Tendance | 28/09 04h | 28/09 12h | 60 € | 🟢 +5.10 € (+8.6 %) | objectif |
| XRP | Tendance | 27/09 00h | 28/09 00h | 187 € | 🔴 -9.45 € (-5.1 %) | stop-loss |
