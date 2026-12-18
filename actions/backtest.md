# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.03 %** | -4.65 % | -5.84 % |
| Valeur finale | 929.68 € | 953.49 € | 941.59 € |

38 trades · réussite 47 % · gain moyen -0.60 % par trade · chute max 9.9 %
Signaux repérés au total (avant filtre de probabilité) : 330

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 30 | 47 % | -42.37 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 8 | 50 % | -27.94 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 14/12 16h | 15/12 08h | 262 € | 🔴 -5.61 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 261 € | 🟢 +2.47 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 260 € | 🟢 +1.32 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 261 € | 🟢 +0.34 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 246 € | 🔴 -15.14 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 272 € | 🔴 -4.86 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 277 € | 🔴 -8.81 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 276 € | 🟢 +2.35 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 287 € | 🔴 -4.75 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 286 € | 🔴 -8.57 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 287 € | 🔴 -6.10 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 284 € | 🟢 +5.87 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 283 € | 🟢 +0.72 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 293 € | 🔴 -9.86 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 293 € | 🔴 -5.92 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 296 € | 🔴 -5.05 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 299 € | 🔴 -5.32 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 302 € | 🔴 -6.06 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 306 € | 🔴 -6.42 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 310 € | 🔴 -6.58 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 316 € | 🔴 -4.23 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 315 € | 🔴 -5.41 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 316 € | 🟢 +4.84 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 316 € | 🔴 -5.56 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 315 € | 🟢 +5.99 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 310 € | 🔴 -4.88 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 305 € | 🟢 +1.36 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 92 € | 🟢 +1.92 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 306 € | 🟢 +5.92 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 306 € | 🟢 +6.94 € (+2.3 %) | objectif |
| APPLE | Tendance | 06/10 12h | 07/10 08h | 305 € | 🟢 +2.79 € (+0.9 %) | objectif |
| GOOGLE | Tendance | 02/10 08h | 07/10 08h | 297 € | 🟢 +3.72 € (+1.2 %) | durée max |
| META | Tendance | 04/10 20h | 05/10 08h | 299 € | 🟢 +2.83 € (+0.9 %) | objectif |
| MICROSOFT | Tendance | 30/09 08h | 05/10 08h | 295 € | 🟢 +7.46 € (+2.5 %) | objectif |
| META | Tendance | 29/09 12h | 04/10 12h | 301 € | 🔴 -3.77 € (-1.2 %) | durée max |
| NASDAQ | Tendance | 30/09 08h | 02/10 08h | 96 € | 🟢 +1.02 € (+1.1 %) | objectif |
| SP500 | Tendance | 29/09 16h | 02/10 08h | 301 € | 🟢 +1.09 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 29/09 12h | 30/09 08h | 301 € | 🔴 -6.36 € (-2.1 %) | stop-loss |
