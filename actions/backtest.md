# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-6.44 %** | -4.07 % | -5.26 % |
| Valeur finale | 935.56 € | 959.33 € | 947.44 € |

46 trades · réussite 46 % · gain moyen -0.50 % par trade · chute max 10.2 %
Signaux repérés au total (avant filtre de probabilité) : 319

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 41 | 46 % | -40.75 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 5 | 40 % | -26.94 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| TESLA | Rebond | 10/12 00h | 12/12 00h | 261 € | 🟢 +0.34 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 246 € | 🔴 -15.16 € (-6.2 %) | stop-loss |
| SP500 | Tendance | 06/12 04h | 07/12 08h | 278 € | 🔴 -4.67 € (-1.7 %) | stop-loss |
| TESLA | Tendance | 06/12 08h | 06/12 20h | 278 € | 🔴 -8.37 € (-3.0 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 283 € | 🔴 -5.05 € (-1.8 %) | pas de rebond |
| TESLA | Tendance | 04/12 04h | 04/12 20h | 289 € | 🔴 -10.25 € (-3.5 %) | stop-loss |
| AMAZON | Tendance | 03/12 08h | 04/12 08h | 302 € | 🔴 -8.25 € (-2.7 %) | stop-loss |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 299 € | 🔴 -9.51 € (-3.2 %) | stop-loss |
| META | Tendance | 03/12 08h | 03/12 20h | 302 € | 🔴 -8.43 € (-2.8 %) | stop-loss |
| APPLE | Tendance | 25/11 12h | 30/11 12h | 288 € | 🟢 +0.32 € (+0.1 %) | durée max |
| TESLA | Tendance | 25/11 12h | 30/11 08h | 288 € | 🟢 +22.23 € (+7.7 %) | objectif |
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
