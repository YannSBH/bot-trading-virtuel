# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-0.41 %** | -40.23 % | -20.32 % |
| Valeur finale | 995.87 € | 597.66 € | 796.76 € |

33 trades · réussite 42 % · gain moyen +0.24 % par trade · chute max 8.8 %
Signaux repérés au total (avant filtre de probabilité) : 324

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 33 | 42 % | -17.21 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | +5.42 % | -35.27 % | 15 | 67 % | 3.9 % |
| Deuxième moitié | -5.46 % | -8.15 % | 18 | 22 % | 8.8 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 33 | 42 % | -17.21 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| LINK | Tendance ↓ | 29/12 00h | 30/12 20h | 54 € | 🔴 -2.50 € (-4.6 %) | stop-loss |
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 199 € | 🔴 -11.49 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 200 € | 🔴 -7.41 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 203 € | 🔴 -9.27 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 205 € | 🔴 -10.24 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 205 € | 🟢 +1.96 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 82 € | 🔴 -4.88 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 174 € | 🔴 -1.00 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 145 € | 🔴 -0.41 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 140 € | 🟢 +7.56 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 145 € | 🔴 -8.61 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 146 € | 🔴 -10.50 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 185 € | 🔴 -12.84 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 205 € | 🔴 -10.98 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 65 € | 🟢 +5.16 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 204 € | 🟢 +17.98 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 200 € | 🔴 -1.59 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 211 € | 🔴 -12.32 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 51 € | 🟢 +4.42 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 207 € | 🟢 +18.69 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 206 € | 🟢 +3.86 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 57 € | 🟢 +5.79 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 198 € | 🟢 +11.74 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 198 € | 🟢 +14.48 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 53 € | 🟢 +2.16 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 181 € | 🔴 -11.70 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 174 € | 🟢 +8.58 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 74 € | 🟢 +6.23 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 191 € | 🟢 +13.77 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 76 € | 🔴 -2.20 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 195 € | 🔴 -10.27 € (-5.3 %) | stop-loss |
| XRP | Tendance ↓ | 25/10 00h | 27/10 16h | 201 € | 🔴 -8.19 € (-4.1 %) | stop-loss |
| OR | Tendance ↓ | 26/10 12h | 27/10 08h | 200 € | 🔴 -3.19 € (-1.6 %) | stop-loss |
