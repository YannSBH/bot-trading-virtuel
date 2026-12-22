# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-0.05 %** | -41.16 % | -20.60 % |
| Valeur finale | 999.51 € | 588.42 € | 793.96 € |

33 trades · réussite 42 % · gain moyen +0.19 % par trade · chute max 5.8 %
Signaux repérés au total (avant filtre de probabilité) : 348

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 3 | 0 % | -16.33 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 28 | 50 % | +23.52 € |
| Cassure ↓ | 2 | 0 % | -10.65 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -2.34 % | -19.29 % | 12 | 25 % | 5.8 % |
| Deuxième moitié | +2.02 % | -27.38 % | 20 | 50 % | 5.0 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 3 | 0 % | -16.33 € |
| Paris à la baisse | 30 | 47 % | +12.87 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 85 € | 🔴 -5.02 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 165 € | 🔴 -0.95 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 138 € | 🔴 -0.39 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 144 € | 🟢 +7.78 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 149 € | 🔴 -8.85 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 150 € | 🔴 -10.81 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 176 € | 🔴 -12.22 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 195 € | 🔴 -10.46 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 73 € | 🟢 +5.81 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 194 € | 🟢 +17.10 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 190 € | 🔴 -1.52 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 206 € | 🔴 -12.02 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 50 € | 🟢 +4.33 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 202 € | 🟢 +18.22 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 201 € | 🟢 +3.76 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 66 € | 🟢 +6.64 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 188 € | 🟢 +11.15 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 188 € | 🟢 +13.75 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 62 € | 🟢 +2.50 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 172 € | 🔴 -11.10 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 165 € | 🟢 +8.14 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 82 € | 🟢 +6.84 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 181 € | 🟢 +13.07 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 84 € | 🔴 -2.41 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 185 € | 🔴 -9.75 € (-5.3 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 194 € | 🟢 +0.29 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 54 € | 🔴 -2.49 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 189 € | 🔴 -7.87 € (-4.2 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 194 € | 🔴 -8.47 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 54 € | 🔴 -2.18 € (-4.0 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 49 € | 🔴 -2.99 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.87 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.47 € (-3.2 %) | stop-loss |
