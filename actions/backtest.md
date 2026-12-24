# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.46 %** | +0.37 % | -3.54 % |
| Valeur finale | 925.44 € | 1003.68 € | 964.56 € |

31 trades · réussite 42 % · gain moyen -0.82 % par trade · chute max 9.8 %
Signaux repérés au total (avant filtre de probabilité) : 315

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 22 | 36 % | -50.12 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -24.44 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.10 % | -1.18 % | 19 | 42 % | 5.8 % |
| Deuxième moitié | -4.63 % | +1.36 % | 12 | 42 % | 5.6 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 31 | 42 % | -74.56 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 256 € | 🟢 +3.05 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 258 € | 🔴 -5.53 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 257 € | 🟢 +2.43 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 256 € | 🟢 +1.30 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 257 € | 🟢 +0.34 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 242 € | 🔴 -14.89 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 268 € | 🔴 -4.78 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 273 € | 🔴 -8.67 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 271 € | 🟢 +2.31 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 282 € | 🔴 -4.67 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 282 € | 🔴 -8.43 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 282 € | 🔴 -6.00 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 280 € | 🟢 +5.77 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 279 € | 🟢 +0.71 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 288 € | 🔴 -9.70 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 288 € | 🔴 -5.83 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 291 € | 🔴 -4.96 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 294 € | 🔴 -5.23 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 297 € | 🔴 -5.96 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 301 € | 🔴 -6.31 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 305 € | 🔴 -6.47 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 310 € | 🔴 -4.15 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 310 € | 🔴 -5.31 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 310 € | 🟢 +4.75 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 311 € | 🔴 -5.46 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 309 € | 🟢 +5.88 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 304 € | 🔴 -4.79 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 300 € | 🟢 +1.33 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 99 € | 🟢 +2.07 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 300 € | 🟢 +5.82 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 301 € | 🟢 +6.82 € (+2.3 %) | objectif |
