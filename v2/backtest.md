# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-2.94 %** | -41.65 % | -22.30 % |
| Valeur finale | 970.58 € | 583.49 € | 777.04 € |

37 trades · réussite 41 % · gain moyen -0.09 % par trade · chute max 6.9 %
Signaux repérés au total (avant filtre de probabilité) : 349

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 3 | 0 % | -16.33 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 32 | 47 % | +5.26 € |
| Cassure ↓ | 2 | 0 % | -10.65 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.46 % | -24.47 % | 15 | 27 % | 6.9 % |
| Deuxième moitié | +1.21 % | -23.13 % | 21 | 52 % | 6.3 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 3 | 0 % | -16.33 € |
| Paris à la baisse | 34 | 44 % | -5.39 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 195 € | 🔴 -9.74 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 196 € | 🟢 +1.87 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 87 € | 🔴 -5.19 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 162 € | 🔴 -0.93 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 136 € | 🔴 -0.38 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 146 € | 🟢 +7.86 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 150 € | 🔴 -8.94 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 152 € | 🔴 -10.92 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 173 € | 🔴 -11.98 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 191 € | 🔴 -10.25 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 76 € | 🟢 +6.06 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 190 € | 🟢 +16.74 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 186 € | 🔴 -1.49 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 204 € | 🔴 -11.89 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 53 € | 🟢 +4.61 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 197 € | 🟢 +17.84 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 197 € | 🟢 +3.69 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 69 € | 🟢 +6.97 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 184 € | 🟢 +10.92 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 184 € | 🟢 +13.45 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 65 € | 🟢 +2.64 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 168 € | 🔴 -10.86 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 161 € | 🟢 +7.97 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 85 € | 🟢 +7.08 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 177 € | 🟢 +12.78 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 87 € | 🔴 -2.49 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 181 € | 🔴 -9.53 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 186 € | 🔴 -7.60 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 186 € | 🔴 -2.96 € (-1.6 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 194 € | 🟢 +0.29 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 54 € | 🔴 -2.49 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 189 € | 🔴 -7.87 € (-4.2 %) | stop-loss |
| SOL | Cassure ↓ | 18/10 12h | 18/10 20h | 194 € | 🔴 -8.47 € (-4.4 %) | stop-loss |
| XRP | Cassure ↓ | 18/10 12h | 18/10 16h | 54 € | 🔴 -2.18 € (-4.0 %) | stop-loss |
| DOT | Tendance | 05/10 12h | 06/10 20h | 49 € | 🔴 -2.99 € (-6.1 %) | stop-loss |
| XRP | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.87 € (-3.4 %) | stop-loss |
| SOL | Tendance | 05/10 12h | 06/10 20h | 201 € | 🔴 -6.47 € (-3.2 %) | stop-loss |
