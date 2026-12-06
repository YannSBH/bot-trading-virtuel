# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 131 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+14.10 %** | -16.01 % |
| Valeur finale | 1140.96 € | 839.89 € |

59 trades · réussite 51 % · gain moyen +0.84 % par trade · chute max 12.8 %
Signaux repérés au total (avant filtre de probabilité) : 560

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 21 | 29 % | -66.51 € |
| Rebond | 15 | 47 % | -27.65 € |
| Tendance ↓ | 23 | 74 % | +235.12 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 12h | 04/12 12h | 374 € | 🟢 +43.61 € (+11.7 %) | objectif |
| BTC | Rebond | 03/12 08h | 04/12 00h | 328 € | 🔴 -24.85 € (-7.6 %) | stop-loss |
| AVAX | Tendance ↓ | 01/12 16h | 03/12 04h | 414 € | 🟢 +25.25 € (+6.1 %) | objectif |
| ETH | Tendance ↓ | 30/11 00h | 03/12 04h | 215 € | 🟢 +14.86 € (+6.9 %) | objectif |
| BTC | Tendance ↓ | 30/11 00h | 03/12 04h | 425 € | 🟢 +25.71 € (+6.0 %) | objectif |
| XRP | Tendance ↓ | 29/11 16h | 01/12 04h | 428 € | 🔴 -11.10 € (-2.6 %) | fin de baisse |
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 442 € | 🔴 -17.57 € (-4.0 %) | stop-loss |
| DOGE | Tendance ↓ | 23/11 20h | 28/11 20h | 234 € | 🔴 -3.72 € (-1.6 %) | durée max |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 434 € | 🟢 +3.89 € (+0.9 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 404 € | 🟢 +11.77 € (+2.9 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 448 € | 🔴 -24.95 € (-5.6 %) | stop-loss |
| LTC | Rebond | 21/11 00h | 23/11 00h | 112 € | 🟢 +3.82 € (+3.4 %) | pas de rebond |
| DOT | Rebond | 20/11 12h | 22/11 12h | 344 € | 🔴 -0.23 € (-0.1 %) | pas de rebond |
| AVAX | Rebond | 21/11 00h | 22/11 04h | 289 € | 🟢 +13.96 € (+4.8 %) | rebond atteint |
| BTC | Rebond | 21/11 00h | 22/11 04h | 321 € | 🟢 +15.39 € (+4.8 %) | rebond atteint |
| LTC | Rebond | 20/11 12h | 21/11 00h | 48 € | 🔴 -2.82 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 265 € | 🟢 +25.08 € (+9.4 %) | objectif |
| XRP | Tendance ↓ | 17/11 20h | 20/11 20h | 352 € | 🟢 +33.21 € (+9.4 %) | objectif |
| LINK | Tendance ↓ | 19/11 08h | 20/11 12h | 363 € | 🟢 +26.11 € (+7.2 %) | objectif |
| OR | Tendance ↓ | 17/11 12h | 18/11 20h | 356 € | 🟢 +9.44 € (+2.6 %) | objectif |
| DOGE | Rebond | 14/11 20h | 16/11 20h | 218 € | 🟢 +0.96 € (+0.4 %) | pas de rebond |
| ADA | Rebond | 14/11 20h | 16/11 20h | 214 € | 🟢 +3.82 € (+1.8 %) | pas de rebond |
| SOL | Rebond | 14/11 20h | 16/11 20h | 217 € | 🟢 +3.41 € (+1.6 %) | pas de rebond |
| BTC | Rebond | 14/11 20h | 16/11 20h | 305 € | 🔴 -0.58 € (-0.2 %) | pas de rebond |
| BTC | Rebond | 14/11 12h | 14/11 20h | 363 € | 🔴 -18.48 € (-5.1 %) | stop-loss |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 260 € | 🟢 +23.94 € (+9.2 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 345 € | 🔴 -15.72 € (-4.6 %) | stop-loss |
| ADA | Tendance ↓ | 11/11 16h | 14/11 08h | 144 € | 🟢 +11.18 € (+7.8 %) | objectif |
| DOT | Tendance ↓ | 11/11 12h | 14/11 08h | 146 € | 🟢 +11.08 € (+7.6 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 229 € | 🟢 +10.97 € (+4.8 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 12/11 20h | 228 € | 🟢 +10.86 € (+4.8 %) | objectif |
| ETH | Rebond | 08/11 20h | 10/11 08h | 268 € | 🔴 -12.40 € (-4.6 %) | stop-loss |
| LINK | Tendance ↓ | 01/11 12h | 06/11 12h | 267 € | 🟢 +6.91 € (+2.6 %) | durée max |
| LTC | Tendance ↓ | 01/11 04h | 05/11 08h | 265 € | 🟢 +15.67 € (+5.9 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 139 € | 🔴 -4.57 € (-3.3 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 267 € | 🔴 -12.51 € (-4.7 %) | stop-loss |
| OR | Rebond | 23/10 00h | 25/10 00h | 266 € | 🔴 -2.49 € (-0.9 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 262 € | 🟢 +8.56 € (+3.3 %) | rebond atteint |
| BTC | Cassure | 01/10 20h | 06/10 12h | 275 € | 🔴 -0.83 € (-0.3 %) | cassure ratée |
| LTC | Cassure | 02/10 00h | 05/10 16h | 143 € | 🟢 +0.10 € (+0.1 %) | cassure ratée |
