# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **+8.14 %** | -32.69 % | -12.27 % |
| Valeur finale | 1081.40 € | 673.11 € | 877.26 € |

24 trades · réussite 50 % · gain moyen +1.28 % par trade · chute max 9.4 %
Signaux repérés au total (avant filtre de probabilité) : 309

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 7 | 29 % | -35.73 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 17 | 59 % | +116.69 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 375 € | 🔴 -20.12 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 281 € | 🟢 +22.31 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 388 € | 🟢 +34.08 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 378 € | 🔴 -3.02 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 433 € | 🔴 -25.23 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 240 € | 🟢 +20.73 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 387 € | 🟢 +34.96 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 384 € | 🟢 +7.18 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 316 € | 🟢 +31.91 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 262 € | 🟢 +15.54 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 262 € | 🟢 +19.16 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 265 € | 🟢 +10.74 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 242 € | 🔴 -15.63 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 248 € | 🟢 +12.25 € (+4.9 %) | durée max |
| ETH | Tendance ↓ | 02/11 00h | 04/11 08h | 157 € | 🔴 -5.45 € (-3.5 %) | stop-loss |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 281 € | 🔴 -8.08 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 278 € | 🔴 -14.64 € (-5.3 %) | stop-loss |
| AVAX | Tendance | 02/10 20h | 08/10 08h | 255 € | 🔴 -16.57 € (-6.5 %) | stop-loss |
| SOL | Tendance | 29/09 00h | 07/10 20h | 302 € | 🔴 -7.98 € (-2.6 %) | fin de tendance |
| ETH | Tendance | 28/09 16h | 07/10 04h | 301 € | 🔴 -9.28 € (-3.1 %) | stop-loss |
| XRP | Tendance | 06/10 04h | 06/10 20h | 145 € | 🔴 -4.72 € (-3.3 %) | stop-loss |
| ADA | Tendance | 29/09 00h | 06/10 04h | 95 € | 🟢 +10.77 € (+11.3 %) | objectif |
| DOT | Tendance | 02/10 00h | 02/10 12h | 255 € | 🔴 -17.53 € (-6.9 %) | stop-loss |
| BTC | Tendance | 29/09 00h | 02/10 00h | 302 € | 🟢 +9.58 € (+3.2 %) | objectif |
