# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-3.49 %** | -38.24 % | -20.86 % |
| Valeur finale | 965.13 € | 617.64 € | 791.38 € |

37 trades · réussite 41 % · gain moyen -0.13 % par trade · chute max 8.2 %
Signaux repérés au total (avant filtre de probabilité) : 336

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 35 | 43 % | -22.78 € |
| Cassure ↓ | 2 | 0 % | -10.72 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -0.68 % | -26.15 % | 14 | 36 % | 5.3 % |
| Deuxième moitié | -0.97 % | -16.62 % | 22 | 41 % | 8.3 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 37 | 41 % | -33.50 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 191 € | 🔴 -11.05 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 192 € | 🔴 -7.12 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 198 € | 🔴 -9.03 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 201 € | 🔴 -10.04 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 201 € | 🟢 +1.92 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 84 € | 🔴 -4.98 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 167 € | 🔴 -0.96 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 140 € | 🔴 -0.39 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 144 € | 🟢 +7.73 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 148 € | 🔴 -8.80 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 149 € | 🔴 -10.75 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 178 € | 🔴 -12.35 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 197 € | 🔴 -10.57 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 72 € | 🟢 +5.68 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 197 € | 🟢 +17.28 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 192 € | 🔴 -1.53 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 207 € | 🔴 -12.08 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 50 € | 🟢 +4.34 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 203 € | 🟢 +18.33 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 202 € | 🟢 +3.78 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 64 € | 🟢 +6.47 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 190 € | 🟢 +11.28 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 190 € | 🟢 +13.90 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 60 € | 🟢 +2.43 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 174 € | 🔴 -11.22 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 167 € | 🟢 +8.24 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 80 € | 🟢 +6.72 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 183 € | 🟢 +13.21 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 82 € | 🔴 -2.37 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 187 € | 🔴 -9.86 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 192 € | 🔴 -7.86 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 192 € | 🔴 -3.06 € (-1.6 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 201 € | 🟢 +0.30 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 48 € | 🔴 -2.23 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 196 € | 🔴 -8.14 € (-4.2 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 200 € | 🔴 -8.76 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 49 € | 🔴 -1.96 € (-4.0 %) | stop-loss |
