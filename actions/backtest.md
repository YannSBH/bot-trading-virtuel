# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-8.29 %** | +0.37 % | -3.96 % |
| Valeur finale | 917.14 € | 1003.68 € | 960.41 € |

26 trades · réussite 35 % · gain moyen -1.16 % par trade · chute max 9.1 %
Signaux repérés au total (avant filtre de probabilité) : 310

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 17 | 24 % | -58.86 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -24.00 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -4.01 % | -2.54 % | 14 | 29 % | 5.1 % |
| Deuxième moitié | -4.63 % | +2.88 % | 12 | 42 % | 5.6 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 26 | 35 % | -82.86 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 251 € | 🟢 +2.99 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 253 € | 🔴 -5.43 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 252 € | 🟢 +2.39 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 251 € | 🟢 +1.27 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 252 € | 🟢 +0.33 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 238 € | 🔴 -14.62 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 263 € | 🔴 -4.69 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 268 € | 🔴 -8.51 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 266 € | 🟢 +2.27 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 277 € | 🔴 -4.58 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 276 € | 🔴 -8.27 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 277 € | 🔴 -5.89 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 275 € | 🟢 +5.66 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 273 € | 🟢 +0.70 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 282 € | 🔴 -9.52 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 282 € | 🔴 -5.72 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 285 € | 🔴 -4.87 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 288 € | 🔴 -5.13 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 292 € | 🔴 -6.11 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 295 € | 🔴 -6.27 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 300 € | 🔴 -4.02 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 300 € | 🔴 -5.15 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 300 € | 🟢 +4.60 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 301 € | 🔴 -5.29 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 301 € | 🟢 +5.72 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 300 € | 🔴 -4.72 € (-1.6 %) | stop-loss |
