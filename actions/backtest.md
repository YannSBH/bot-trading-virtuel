# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.23 %** | -0.03 % | -3.63 % |
| Valeur finale | 927.74 € | 999.67 € | 963.70 € |

32 trades · réussite 44 % · gain moyen -0.77 % par trade · chute max 9.8 %
Signaux repérés au total (avant filtre de probabilité) : 322

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 23 | 39 % | -47.69 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -24.58 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -2.90 % | -2.42 % | 18 | 39 % | 5.8 % |
| Deuxième moitié | -4.63 % | +2.21 % | 12 | 42 % | 5.6 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 32 | 44 % | -72.27 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 257 € | 🟢 +3.06 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 259 € | 🔴 -5.55 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 258 € | 🟢 +2.44 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 257 € | 🟢 +1.30 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 258 € | 🟢 +0.34 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 243 € | 🔴 -14.97 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 269 € | 🔴 -4.80 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 274 € | 🔴 -8.72 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 273 € | 🟢 +2.32 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 284 € | 🔴 -4.70 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 283 € | 🔴 -8.47 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 284 € | 🔴 -6.04 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 281 € | 🟢 +5.80 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 280 € | 🟢 +0.72 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 289 € | 🔴 -9.75 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 289 € | 🔴 -5.86 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 292 € | 🔴 -4.99 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 295 € | 🔴 -5.26 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 17/10 04h | 20/10 08h | 299 € | 🔴 -5.99 € (-2.0 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 303 € | 🔴 -6.34 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 307 € | 🔴 -6.51 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 312 € | 🔴 -4.18 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 311 € | 🔴 -5.34 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 312 € | 🟢 +4.78 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 313 € | 🔴 -5.49 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 09/10 12h | 13/10 08h | 311 € | 🟢 +5.92 € (+1.9 %) | objectif |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 306 € | 🔴 -4.82 € (-1.6 %) | stop-loss |
| SP500 | Tendance | 08/10 16h | 12/10 16h | 302 € | 🟢 +1.34 € (+0.4 %) | objectif |
| MICROSOFT | Tendance | 09/10 04h | 12/10 08h | 97 € | 🟢 +2.03 € (+2.1 %) | objectif |
| AMAZON | Tendance | 08/10 20h | 09/10 12h | 302 € | 🟢 +5.85 € (+1.9 %) | objectif |
| TESLA | Tendance | 08/10 12h | 09/10 08h | 302 € | 🟢 +6.86 € (+2.3 %) | objectif |
| APPLE | Tendance | 06/10 12h | 07/10 08h | 301 € | 🟢 +2.75 € (+0.9 %) | objectif |
