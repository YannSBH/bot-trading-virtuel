# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder |
|---|---|---|
| Performance | **+2.38 %** | -25.61 % |
| Valeur finale | 1023.77 € | 743.88 € |

34 trades · réussite 50 % · gain moyen +0.28 % par trade · chute max 8.4 %
Signaux repérés au total (avant filtre de probabilité) : 346

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 8 | 50 % | -25.18 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 25 % | -22.34 € |
| Tendance ↓ | 18 | 61 % | +56.12 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOGE | Tendance ↓ | 28/11 20h | 29/11 12h | 395 € | 🔴 -16.83 € (-4.3 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 28/11 20h | 301 € | 🟢 +1.79 € (+0.6 %) | durée max |
| DOT | Tendance ↓ | 23/11 16h | 28/11 16h | 346 € | 🟢 +13.23 € (+3.8 %) | durée max |
| ETH | Tendance ↓ | 23/11 16h | 28/11 16h | 354 € | 🟢 +9.30 € (+2.6 %) | durée max |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 394 € | 🔴 -22.98 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 263 € | 🟢 +22.75 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 351 € | 🟢 +31.76 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 349 € | 🟢 +6.53 € (+1.9 %) | objectif |
| BTC | Rebond | 13/11 04h | 14/11 08h | 135 € | 🔴 -6.22 € (-4.6 %) | stop-loss |
| OR | Rebond | 12/11 12h | 14/11 08h | 270 € | 🔴 -6.33 € (-2.4 %) | stop-loss |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 268 € | 🟢 +15.89 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 268 € | 🟢 +19.59 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 129 € | 🟢 +5.24 € (+4.0 %) | objectif |
| ETH | Rebond | 10/11 12h | 12/11 12h | 273 € | 🔴 -2.90 € (-1.1 %) | pas de rebond |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 247 € | 🔴 -15.94 € (-6.5 %) | stop-loss |
| ETH | Rebond | 08/11 20h | 10/11 08h | 281 € | 🔴 -12.84 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 120 € | 🟢 +10.07 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 137 € | 🟢 +9.87 € (+7.2 %) | objectif |
| LINK | Tendance ↓ | 31/10 00h | 05/11 00h | 256 € | 🔴 -5.59 € (-2.2 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 146 € | 🔴 -5.06 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 291 € | 🔴 -8.36 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 288 € | 🔴 -15.14 € (-5.3 %) | stop-loss |
| OR | Rebond | 30/10 16h | 01/11 16h | 290 € | 🔴 -1.20 € (-0.4 %) | pas de rebond |
| OR | Rebond | 23/10 20h | 25/10 20h | 291 € | 🔴 -1.68 € (-0.6 %) | pas de rebond |
| ETH | Rebond | 15/10 00h | 16/10 04h | 286 € | 🟢 +8.43 € (+3.0 %) | rebond atteint |
| OR | Rebond | 14/10 12h | 15/10 12h | 286 € | 🟢 +0.40 € (+0.1 %) | rebond atteint |
| AVAX | Tendance | 05/10 16h | 08/10 00h | 108 € | 🔴 -4.63 € (-4.3 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 286 € | 🔴 -17.52 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 312 € | 🔴 -10.67 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 312 € | 🔴 -10.05 € (-3.2 %) | stop-loss |
| DOT | Tendance | 29/09 20h | 04/10 20h | 116 € | 🟢 +2.38 € (+2.0 %) | durée max |
| SOL | Tendance | 29/09 16h | 04/10 16h | 220 € | 🟢 +4.60 € (+2.1 %) | durée max |
| ETH | Tendance | 28/09 16h | 03/10 16h | 218 € | 🟢 +0.75 € (+0.3 %) | durée max |
| BTC | Tendance | 29/09 12h | 02/10 00h | 301 € | 🟢 +9.96 € (+3.3 %) | objectif |
