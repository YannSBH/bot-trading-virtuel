# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-6.64 %** | -1.63 % | -4.14 % |
| Valeur finale | 933.59 € | 983.70 € | 958.64 € |

40 trades · réussite 45 % · gain moyen -0.50 % par trade · chute max 9.5 %
Signaux repérés au total (avant filtre de probabilité) : 309

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 37 | 46 % | -49.08 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 3 | 33 % | -11.48 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 271 € | 🔴 -4.83 € (-1.8 %) | pas de rebond |
| TESLA | Tendance | 04/12 04h | 04/12 20h | 276 € | 🔴 -9.81 € (-3.5 %) | stop-loss |
| AMAZON | Tendance | 03/12 08h | 04/12 08h | 288 € | 🔴 -7.89 € (-2.7 %) | stop-loss |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 286 € | 🔴 -9.09 € (-3.2 %) | stop-loss |
| META | Tendance | 03/12 08h | 03/12 20h | 288 € | 🔴 -8.06 € (-2.8 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 287 € | 🟢 +2.44 € (+0.8 %) | rebond atteint |
| TESLA | Tendance | 17/11 16h | 19/11 12h | 297 € | 🔴 -10.15 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 18/11 08h | 19/11 08h | 295 € | 🔴 -6.16 € (-2.1 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 305 € | 🔴 -9.14 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 306 € | 🔴 -6.51 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 303 € | 🟢 +6.25 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 302 € | 🟢 +0.77 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 312 € | 🔴 -10.52 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 312 € | 🔴 -6.32 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 26/10 08h | 29/10 16h | 309 € | 🟢 +4.13 € (+1.3 %) | objectif |
| TESLA | Tendance | 22/10 04h | 26/10 08h | 302 € | 🟢 +17.14 € (+5.7 %) | objectif |
| APPLE | Tendance | 26/10 00h | 26/10 04h | 303 € | 🔴 -4.37 € (-1.4 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 305 € | 🔴 -6.12 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 309 € | 🔴 -6.48 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 313 € | 🔴 -6.65 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 319 € | 🔴 -4.27 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 318 € | 🔴 -5.46 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 319 € | 🟢 +4.89 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 320 € | 🔴 -5.62 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 318 € | 🟢 +6.05 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 313 € | 🔴 -4.93 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 308 € | 🟢 +1.37 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 87 € | 🟢 +1.83 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 309 € | 🟢 +5.98 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 309 € | 🟢 +7.01 € (+2.3 %) | objectif |
| APPLE | Tendance | 06/10 12h | 07/10 08h | 308 € | 🟢 +2.81 € (+0.9 %) | objectif |
| GOOGLE | Tendance | 02/10 08h | 07/10 08h | 300 € | 🟢 +3.75 € (+1.2 %) | durée max |
| META | Tendance | 04/10 20h | 05/10 08h | 302 € | 🟢 +2.86 € (+0.9 %) | objectif |
| MICROSOFT | Tendance | 30/09 08h | 05/10 08h | 293 € | 🟢 +7.42 € (+2.5 %) | objectif |
| META | Tendance | 29/09 12h | 04/10 12h | 98 € | 🔴 -1.23 € (-1.2 %) | durée max |
| SP500 | Tendance | 29/09 00h | 01/10 08h | 302 € | 🟢 +0.87 € (+0.3 %) | objectif |
| NASDAQ | Tendance | 29/09 04h | 01/10 00h | 301 € | 🟢 +2.52 € (+0.8 %) | objectif |
| MICROSOFT | Tendance | 29/09 12h | 30/09 08h | 300 € | 🔴 -6.35 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 28/09 04h | 28/09 08h | 301 € | 🔴 -3.40 € (-1.1 %) | stop-loss |
| NVIDIA | Tendance | 28/09 04h | 28/09 08h | 301 € | 🟢 +4.71 € (+1.6 %) | objectif |
