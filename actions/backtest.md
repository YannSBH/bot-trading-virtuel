# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-8.77 %** | -0.30 % | -4.53 % |
| Valeur finale | 912.33 € | 997.00 € | 954.66 € |

25 trades · réussite 32 % · gain moyen -1.28 % par trade · chute max 9.5 %
Signaux repérés au total (avant filtre de probabilité) : 309

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 16 | 19 % | -63.91 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -23.74 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -4.54 % | -2.11 % | 13 | 23 % | 5.6 % |
| Deuxième moitié | -4.63 % | +1.71 % | 12 | 42 % | 5.6 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 25 | 32 % | -87.65 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 249 € | 🟢 +2.96 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 250 € | 🔴 -5.37 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 250 € | 🟢 +2.36 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 249 € | 🟢 +1.26 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 250 € | 🟢 +0.33 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 235 € | 🔴 -14.47 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 260 € | 🔴 -4.64 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 265 € | 🔴 -8.42 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 264 € | 🟢 +2.25 € (+0.8 %) | rebond atteint |
| SP500 | Tendance | 14/11 16h | 16/11 12h | 274 € | 🔴 -4.53 € (-1.6 %) | stop-loss |
| TESLA | Tendance | 14/11 20h | 16/11 08h | 273 € | 🔴 -8.18 € (-3.0 %) | stop-loss |
| AMAZON | Tendance | 14/11 16h | 16/11 08h | 274 € | 🔴 -5.83 € (-2.1 %) | stop-loss |
| APPLE | Tendance | 06/11 08h | 11/11 08h | 272 € | 🟢 +5.60 € (+2.1 %) | durée max |
| MICROSOFT | Tendance | 06/11 04h | 11/11 04h | 270 € | 🟢 +0.69 € (+0.3 %) | durée max |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 279 € | 🔴 -9.41 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 279 € | 🔴 -5.65 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 282 € | 🔴 -4.81 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 285 € | 🔴 -5.07 € (-1.8 %) | stop-loss |
| APPLE | Tendance | 16/10 08h | 16/10 12h | 288 € | 🔴 -6.04 € (-2.1 %) | stop-loss |
| MICROSOFT | Tendance | 15/10 08h | 16/10 08h | 292 € | 🔴 -6.20 € (-2.1 %) | stop-loss |
| SP500 | Tendance | 13/10 00h | 14/10 12h | 298 € | 🔴 -3.99 € (-1.3 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 296 € | 🔴 -5.09 € (-1.7 %) | stop-loss |
| GOOGLE | Tendance | 13/10 00h | 14/10 08h | 298 € | 🟢 +4.57 € (+1.5 %) | objectif |
| AMAZON | Tendance | 13/10 08h | 13/10 16h | 298 € | 🔴 -5.23 € (-1.8 %) | stop-loss |
| NASDAQ | Tendance | 09/10 20h | 12/10 20h | 301 € | 🔴 -4.74 € (-1.6 %) | stop-loss |
