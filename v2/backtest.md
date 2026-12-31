# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-0.33 %** | -39.48 % | -19.90 % |
| Valeur finale | 996.74 € | 605.22 € | 800.98 € |

31 trades · réussite 45 % · gain moyen +0.43 % par trade · chute max 8.8 %
Signaux repérés au total (avant filtre de probabilité) : 319

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 31 | 45 % | -6.35 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | +3.74 % | -29.29 % | 11 | 73 % | 3.9 % |
| Deuxième moitié | -3.33 % | -14.86 % | 20 | 30 % | 8.8 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 31 | 45 % | -6.35 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| LINK | Tendance ↓ | 29/12 00h | 30/12 20h | 52 € | 🔴 -2.40 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 202 € | 🔴 -11.67 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 204 € | 🔴 -7.57 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 206 € | 🔴 -9.37 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 207 € | 🔴 -10.35 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 208 € | 🟢 +1.98 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 81 € | 🔴 -4.81 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 178 € | 🔴 -1.02 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 148 € | 🔴 -0.41 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 139 € | 🟢 +7.46 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 143 € | 🔴 -8.49 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 144 € | 🔴 -10.36 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 189 € | 🔴 -13.12 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 209 € | 🔴 -11.22 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 61 € | 🟢 +4.86 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 209 € | 🟢 +18.38 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 204 € | 🔴 -1.63 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 214 € | 🔴 -12.46 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 52 € | 🟢 +4.47 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 209 € | 🟢 +18.90 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 208 € | 🟢 +3.90 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 55 € | 🟢 +5.57 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 201 € | 🟢 +11.96 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 201 € | 🟢 +14.74 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 51 € | 🟢 +2.07 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 185 € | 🔴 -11.97 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 178 € | 🟢 +8.78 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 71 € | 🟢 +5.95 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 195 € | 🟢 +14.09 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 73 € | 🔴 -2.10 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 200 € | 🔴 -10.51 € (-5.3 %) | stop-loss |
