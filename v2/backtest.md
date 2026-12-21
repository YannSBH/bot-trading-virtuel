# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-0.32 %** | -41.64 % | -20.98 % |
| Valeur finale | 996.83 € | 583.56 € | 790.19 € |

31 trades · réussite 42 % · gain moyen +0.31 % par trade · chute max 5.7 %
Signaux repérés au total (avant filtre de probabilité) : 348

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 3 | 0 % | -16.33 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 25 | 52 % | +33.58 € |
| Cassure ↓ | 3 | 0 % | -19.16 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.01 % | -21.54 % | 8 | 0 % | 5.7 % |
| Deuxième moitié | +1.59 % | -25.86 % | 20 | 50 % | 5.0 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 3 | 0 % | -16.33 € |
| Paris à la baisse | 28 | 46 % | +14.42 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 84 € | 🔴 -5.00 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 166 € | 🔴 -0.95 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 139 € | 🔴 -0.39 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 144 € | 🟢 +7.76 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 149 € | 🔴 -8.83 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 150 € | 🔴 -10.79 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 177 € | 🔴 -12.26 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 196 € | 🔴 -10.49 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 73 € | 🟢 +5.77 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 195 € | 🟢 +17.15 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 190 € | 🔴 -1.52 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 207 € | 🔴 -12.04 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 50 € | 🟢 +4.32 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 202 € | 🟢 +18.26 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 201 € | 🟢 +3.77 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 65 € | 🟢 +6.59 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 188 € | 🟢 +11.19 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 188 € | 🟢 +13.79 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 61 € | 🟢 +2.48 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 173 € | 🔴 -11.14 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 165 € | 🟢 +8.17 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 81 € | 🟢 +6.81 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 182 € | 🟢 +13.11 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 83 € | 🔴 -2.40 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 186 € | 🔴 -9.78 € (-5.3 %) | stop-loss |
| ADA | Cassure ↓ | 18/10 12h | 18/10 20h | 54 € | 🔴 -2.90 € (-5.3 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 194 € | 🔴 -8.49 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 194 € | 🔴 -7.77 € (-4.0 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 49 € | 🔴 -2.99 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.87 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.47 € (-3.2 %) | stop-loss |
