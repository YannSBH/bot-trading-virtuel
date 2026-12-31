# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-7.20 %** | -5.10 % | -6.15 % |
| Valeur finale | 928.04 € | 949.02 € | 938.53 € |

19 trades · réussite 32 % · gain moyen -1.37 % par trade · chute max 7.9 %
Signaux repérés au total (avant filtre de probabilité) : 328

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 10 | 10 % | -47.39 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -24.60 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -4.74 % | -6.30 % | 10 | 10 % | 4.7 % |
| Deuxième moitié | -2.71 % | +1.10 % | 9 | 56 % | 3.9 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 19 | 32 % | -71.99 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 257 € | 🟢 +3.06 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 259 € | 🔴 -5.56 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 259 € | 🟢 +2.44 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 257 € | 🟢 +1.30 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 258 € | 🟢 +0.34 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 243 € | 🔴 -14.98 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 269 € | 🔴 -4.81 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 274 € | 🔴 -8.72 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 273 € | 🟢 +2.33 € (+0.8 %) | rebond atteint |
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
