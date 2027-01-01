# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-1.32 %** | -35.20 % | -18.26 % |
| Valeur finale | 986.76 € | 648.05 € | 817.40 € |

37 trades · réussite 46 % · gain moyen +0.44 % par trade · chute max 10.0 %
Signaux repérés au total (avant filtre de probabilité) : 323

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 37 | 46 % | -9.31 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | +5.42 % | -27.33 % | 16 | 69 % | 3.9 % |
| Deuxième moitié | -7.07 % | -11.09 % | 18 | 22 % | 8.8 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 37 | 46 % | -9.31 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| LINK | Tendance ↓ | 29/12 00h | 30/12 20h | 52 € | 🔴 -2.42 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 201 € | 🔴 -11.63 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 203 € | 🔴 -7.53 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 205 € | 🔴 -9.34 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 207 € | 🔴 -10.34 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 15/12 16h | 22/12 04h | 10 € | 🟢 +0.08 € (+0.8 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 210 € | 🔴 -12.48 € (-5.9 %) | stop-loss |
| SOL | Tendance ↓ | 17/12 16h | 18/12 16h | 70 € | 🔴 -3.97 € (-5.7 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 181 € | 🔴 -1.04 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 151 € | 🔴 -0.42 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 137 € | 🟢 +7.36 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 141 € | 🔴 -8.38 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 142 € | 🔴 -10.22 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 193 € | 🔴 -13.38 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 214 € | 🔴 -11.45 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 58 € | 🟢 +4.57 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 213 € | 🟢 +18.75 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 208 € | 🔴 -1.66 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 216 € | 🔴 -12.59 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 52 € | 🟢 +4.52 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 211 € | 🟢 +19.10 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 210 € | 🟢 +3.94 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 56 € | 🟢 +5.63 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 203 € | 🟢 +12.08 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 203 € | 🟢 +14.89 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 52 € | 🟢 +2.09 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 189 € | 🔴 -12.21 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 181 € | 🟢 +8.97 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 68 € | 🟢 +5.68 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 199 € | 🟢 +14.39 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 72 € | 🔴 -2.06 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 202 € | 🔴 -10.64 € (-5.3 %) | stop-loss |
| ETH | Tendance ↓ | 28/10 08h | 29/10 20h | 197 € | 🟢 +8.12 € (+4.1 %) | objectif |
| SOL | Tendance ↓ | 28/10 08h | 29/10 16h | 53 € | 🟢 +2.44 € (+4.6 %) | objectif |
| ADA | Tendance ↓ | 28/10 00h | 29/10 16h | 196 € | 🟢 +11.22 € (+5.7 %) | objectif |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 201 € | 🔴 -8.19 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 200 € | 🔴 -3.19 € (-1.6 %) | stop-loss |
