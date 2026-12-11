# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.87 %** | -5.08 % | -6.47 % |
| Valeur finale | 921.35 € | 949.16 € | 935.25 € |

43 trades · réussite 44 % · gain moyen -0.61 % par trade · chute max 10.6 %
Signaux repérés au total (avant filtre de probabilité) : 313

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 39 | 46 % | -49.83 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 4 | 25 % | -26.36 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| TESLA | Rebond | 07/12 20h | 09/12 16h | 242 € | 🔴 -14.89 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 270 € | 🔴 -4.82 € (-1.8 %) | pas de rebond |
| TESLA | Tendance | 04/12 04h | 04/12 20h | 276 € | 🔴 -9.79 € (-3.5 %) | stop-loss |
| AMAZON | Tendance | 03/12 08h | 04/12 08h | 288 € | 🔴 -7.87 € (-2.7 %) | stop-loss |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 285 € | 🔴 -9.08 € (-3.2 %) | stop-loss |
| META | Tendance | 03/12 08h | 03/12 20h | 288 € | 🔴 -8.04 € (-2.8 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 286 € | 🟢 +2.43 € (+0.8 %) | rebond atteint |
| TESLA | Tendance | 17/11 16h | 19/11 12h | 296 € | 🔴 -10.13 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 18/11 08h | 19/11 08h | 294 € | 🔴 -6.15 € (-2.1 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 305 € | 🔴 -9.13 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 305 € | 🔴 -6.49 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 303 € | 🟢 +6.24 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 301 € | 🟢 +0.77 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 311 € | 🔴 -10.50 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 311 € | 🔴 -6.31 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 26/10 08h | 29/10 16h | 309 € | 🟢 +4.13 € (+1.3 %) | objectif |
| TESLA | Tendance | 22/10 04h | 26/10 08h | 301 € | 🟢 +17.11 € (+5.7 %) | objectif |
| APPLE | Tendance | 26/10 00h | 26/10 04h | 302 € | 🔴 -4.36 € (-1.4 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 305 € | 🔴 -6.11 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 309 € | 🔴 -6.47 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 313 € | 🔴 -6.64 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 318 € | 🔴 -4.26 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 318 € | 🔴 -5.45 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 318 € | 🟢 +4.88 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 319 € | 🔴 -5.61 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 318 € | 🟢 +6.04 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 312 € | 🔴 -4.92 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 308 € | 🟢 +1.37 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 88 € | 🟢 +1.85 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 308 € | 🟢 +5.97 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 309 € | 🟢 +7.00 € (+2.3 %) | objectif |
| APPLE | Tendance | 06/10 12h | 07/10 08h | 307 € | 🟢 +2.81 € (+0.9 %) | objectif |
| GOOGLE | Tendance | 02/10 08h | 07/10 08h | 299 € | 🟢 +3.74 € (+1.2 %) | durée max |
| META | Tendance | 04/10 20h | 05/10 08h | 302 € | 🟢 +2.85 € (+0.9 %) | objectif |
| MICROSOFT | Tendance | 30/09 08h | 05/10 08h | 293 € | 🟢 +7.41 € (+2.5 %) | objectif |
| META | Tendance | 29/09 12h | 04/10 12h | 99 € | 🔴 -1.24 € (-1.2 %) | durée max |
| SP500 | Tendance | 29/09 00h | 01/10 08h | 301 € | 🟢 +0.87 € (+0.3 %) | objectif |
| NASDAQ | Tendance | 29/09 04h | 01/10 00h | 301 € | 🟢 +2.51 € (+0.8 %) | objectif |
| MICROSOFT | Tendance | 29/09 12h | 30/09 08h | 300 € | 🔴 -6.34 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 28/09 04h | 28/09 08h | 300 € | 🔴 -3.39 € (-1.1 %) | stop-loss |
