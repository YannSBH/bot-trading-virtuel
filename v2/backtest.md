# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-1.26 %** | -39.58 % | -20.42 % |
| Valeur finale | 987.38 € | 604.16 € | 795.77 € |

33 trades · réussite 45 % · gain moyen +0.29 % par trade · chute max 8.3 %
Signaux repérés au total (avant filtre de probabilité) : 323

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 0 | 0 % | +0.00 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 0 | 0 % | +0.00 € |
| Tendance ↓ | 33 | 45 % | -13.70 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | +1.75 % | -26.54 % | 10 | 50 % | 3.9 % |
| Deuxième moitié | -3.91 % | -18.08 % | 20 | 35 % | 8.3 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 0 | 0 % | +0.00 € |
| Paris à la baisse | 33 | 45 % | -13.70 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| DOT | Tendance ↓ | 24/12 12h | 25/12 04h | 199 € | 🔴 -11.52 € (-5.8 %) | stop-loss |
| ADA | Tendance ↓ | 22/12 20h | 24/12 00h | 200 € | 🔴 -7.42 € (-3.7 %) | fin de baisse |
| XRP | Tendance ↓ | 22/12 20h | 24/12 00h | 203 € | 🔴 -9.28 € (-4.6 %) | fin de baisse |
| BTC | Tendance ↓ | 20/12 20h | 22/12 16h | 205 € | 🔴 -10.25 € (-5.0 %) | stop-loss |
| OR | Tendance ↓ | 17/12 04h | 22/12 04h | 206 € | 🟢 +1.96 € (+0.9 %) | objectif |
| BTC | Tendance ↓ | 17/12 16h | 18/12 20h | 82 € | 🔴 -4.87 € (-5.9 %) | stop-loss |
| ADA | Tendance ↓ | 09/12 12h | 18/12 04h | 174 € | 🔴 -1.00 € (-0.6 %) | fin de baisse |
| ETH | Tendance ↓ | 07/12 04h | 17/12 04h | 146 € | 🔴 -0.41 € (-0.3 %) | durée max |
| XRP | Tendance ↓ | 13/12 20h | 16/12 08h | 140 € | 🟢 +7.55 € (+5.4 %) | objectif |
| DOT | Tendance ↓ | 12/12 04h | 13/12 20h | 145 € | 🔴 -8.60 € (-6.0 %) | stop-loss |
| AVAX | Tendance ↓ | 08/12 08h | 12/12 00h | 146 € | 🔴 -10.49 € (-7.2 %) | stop-loss |
| XRP | Tendance ↓ | 08/12 08h | 09/12 08h | 185 € | 🔴 -12.87 € (-6.9 %) | stop-loss |
| DOT | Tendance ↓ | 03/12 00h | 03/12 16h | 205 € | 🔴 -11.01 € (-5.4 %) | stop-loss |
| BTC | Tendance ↓ | 23/11 20h | 03/12 04h | 65 € | 🟢 +5.14 € (+7.9 %) | objectif |
| ETH | Tendance ↓ | 23/11 16h | 03/12 04h | 205 € | 🟢 +18.01 € (+8.8 %) | objectif |
| DOT | Tendance ↓ | 23/11 16h | 02/12 20h | 200 € | 🔴 -1.60 € (-0.8 %) | fin de baisse |
| ETH | Tendance ↓ | 22/11 12h | 23/11 08h | 212 € | 🔴 -12.34 € (-5.8 %) | stop-loss |
| XRP | Tendance ↓ | 18/11 08h | 20/11 20h | 51 € | 🟢 +4.43 € (+8.7 %) | objectif |
| SOL | Tendance ↓ | 18/11 08h | 20/11 20h | 207 € | 🟢 +18.71 € (+9.0 %) | objectif |
| OR | Tendance ↓ | 15/11 20h | 18/11 12h | 206 € | 🟢 +3.86 € (+1.9 %) | objectif |
| AVAX | Tendance ↓ | 13/11 16h | 14/11 16h | 57 € | 🟢 +5.75 € (+10.1 %) | objectif |
| LTC | Tendance ↓ | 11/11 12h | 14/11 08h | 198 € | 🟢 +11.77 € (+5.9 %) | objectif |
| ADA | Tendance ↓ | 11/11 12h | 14/11 08h | 198 € | 🟢 +14.51 € (+7.3 %) | objectif |
| BTC | Tendance ↓ | 11/11 16h | 12/11 20h | 53 € | 🟢 +2.15 € (+4.0 %) | objectif |
| AVAX | Tendance ↓ | 10/11 04h | 11/11 04h | 182 € | 🔴 -11.72 € (-6.5 %) | stop-loss |
| LINK | Tendance ↓ | 31/10 00h | 10/11 00h | 174 € | 🟢 +8.60 € (+4.9 %) | durée max |
| DOT | Tendance ↓ | 04/11 12h | 08/11 16h | 74 € | 🟢 +6.21 € (+8.4 %) | objectif |
| SOL | Tendance ↓ | 04/11 12h | 08/11 16h | 191 € | 🟢 +13.80 € (+7.2 %) | objectif |
| BTC | Tendance ↓ | 02/11 00h | 04/11 08h | 76 € | 🔴 -2.19 € (-2.9 %) | stop-loss |
| AVAX | Tendance ↓ | 01/11 12h | 04/11 08h | 196 € | 🔴 -10.30 € (-5.3 %) | stop-loss |
| OR | Tendance ↓ | 15/10 16h | 21/10 20h | 201 € | 🟢 +0.30 € (+0.1 %) | objectif |
| SOL | Tendance ↓ | 19/10 04h | 21/10 08h | 49 € | 🔴 -2.26 € (-4.6 %) | stop-loss |
| ETH | Tendance ↓ | 19/10 04h | 21/10 08h | 200 € | 🔴 -8.32 € (-4.2 %) | stop-loss |
