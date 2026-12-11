# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-6.59 %** | -6.33 % | -6.46 % |
| Valeur finale | 934.11 € | 936.69 € | 935.40 € |

44 trades · réussite 45 % · gain moyen -0.45 % par trade · chute max 9.0 %
Signaux repérés au total (avant filtre de probabilité) : 313

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 40 | 48 % | -32.55 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 4 | 25 % | -27.44 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| TESLA | Rebond | 07/12 20h | 09/12 16h | 251 € | 🔴 -15.43 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 280 € | 🔴 -5.00 € (-1.8 %) | pas de rebond |
| TESLA | Tendance | 04/12 04h | 04/12 20h | 286 € | 🔴 -10.15 € (-3.5 %) | stop-loss |
| AMAZON | Tendance | 03/12 08h | 04/12 08h | 299 € | 🔴 -8.17 € (-2.7 %) | stop-loss |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 296 € | 🔴 -9.42 € (-3.2 %) | stop-loss |
| META | Tendance | 03/12 08h | 03/12 20h | 299 € | 🔴 -8.34 € (-2.8 %) | stop-loss |
| APPLE | Tendance | 25/11 12h | 30/11 12h | 285 € | 🟢 +0.32 € (+0.1 %) | durée max |
| TESLA | Tendance | 25/11 12h | 30/11 08h | 285 € | 🟢 +22.01 € (+7.7 %) | objectif |
| META | Rebond | 21/11 20h | 23/11 00h | 284 € | 🟢 +2.41 € (+0.8 %) | rebond atteint |
| TESLA | Tendance | 17/11 16h | 19/11 12h | 294 € | 🔴 -10.04 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 18/11 08h | 19/11 08h | 292 € | 🔴 -6.09 € (-2.1 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 302 € | 🔴 -9.05 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 303 € | 🔴 -6.44 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 300 € | 🟢 +6.19 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 299 € | 🟢 +0.76 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 309 € | 🔴 -10.41 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 309 € | 🔴 -6.25 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 26/10 08h | 29/10 16h | 306 € | 🟢 +4.09 € (+1.3 %) | objectif |
| TESLA | Tendance | 22/10 04h | 26/10 08h | 299 € | 🟢 +16.97 € (+5.7 %) | objectif |
| APPLE | Tendance | 26/10 00h | 26/10 04h | 300 € | 🔴 -4.32 € (-1.4 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 302 € | 🔴 -6.06 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 306 € | 🔴 -6.41 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 310 € | 🔴 -6.58 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 315 € | 🔴 -4.22 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 315 € | 🔴 -5.40 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 315 € | 🟢 +4.83 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 316 € | 🔴 -5.56 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 315 € | 🟢 +5.98 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 309 € | 🔴 -4.87 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 305 € | 🟢 +1.36 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 92 € | 🟢 +1.93 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 306 € | 🟢 +5.92 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 306 € | 🟢 +6.94 € (+2.3 %) | objectif |
| APPLE | Tendance | 06/10 12h | 07/10 08h | 304 € | 🟢 +2.78 € (+0.9 %) | objectif |
| GOOGLE | Tendance | 02/10 08h | 07/10 08h | 296 € | 🟢 +3.71 € (+1.2 %) | durée max |
| META | Tendance | 04/10 20h | 05/10 08h | 299 € | 🟢 +2.83 € (+0.9 %) | objectif |
| MICROSOFT | Tendance | 30/09 08h | 05/10 08h | 290 € | 🟢 +7.34 € (+2.5 %) | objectif |
| META | Tendance | 29/09 12h | 04/10 12h | 103 € | 🔴 -1.29 € (-1.2 %) | durée max |
| SP500 | Tendance | 29/09 00h | 01/10 08h | 298 € | 🟢 +0.87 € (+0.3 %) | objectif |
| NASDAQ | Tendance | 29/09 04h | 01/10 00h | 298 € | 🟢 +2.49 € (+0.8 %) | objectif |
