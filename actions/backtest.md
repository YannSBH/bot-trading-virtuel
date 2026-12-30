# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-8.95 %** | -3.46 % | -6.20 % |
| Valeur finale | 910.51 € | 965.40 € | 937.95 € |

22 trades · réussite 27 % · gain moyen -1.49 % par trade · chute max 9.7 %
Signaux repérés au total (avant filtre de probabilité) : 319

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 13 | 8 % | -65.85 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -23.65 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -6.58 % | -7.56 % | 13 | 8 % | 6.6 % |
| Deuxième moitié | -2.71 % | +4.27 % | 9 | 56 % | 3.9 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 22 | 27 % | -89.50 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 248 € | 🟢 +2.95 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 249 € | 🔴 -5.35 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 249 € | 🟢 +2.35 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 248 € | 🟢 +1.25 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 249 € | 🟢 +0.33 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 234 € | 🔴 -14.41 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 259 € | 🔴 -4.62 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 264 € | 🔴 -8.39 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 262 € | 🟢 +2.24 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 273 € | 🔴 -4.51 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 272 € | 🔴 -8.15 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 273 € | 🔴 -5.80 € (-2.1 %) | stop-loss |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 282 € | 🔴 -9.50 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 282 € | 🔴 -5.71 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 285 € | 🔴 -4.86 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 288 € | 🔴 -5.12 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 291 € | 🔴 -6.10 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 295 € | 🔴 -6.26 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 301 € | 🔴 -4.03 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 299 € | 🔴 -5.14 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 301 € | 🟢 +4.61 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 300 € | 🔴 -5.28 € (-1.8 %) | stop-loss |
