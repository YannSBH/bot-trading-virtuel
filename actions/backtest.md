# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-6.04 %** | -3.43 % | -4.74 % |
| Valeur finale | 939.64 € | 965.66 € | 952.65 € |

15 trades · réussite 33 % · gain moyen -1.44 % par trade · chute max 6.8 %
Signaux repérés au total (avant filtre de probabilité) : 326

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 6 | 0 % | -35.14 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -25.22 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -3.51 % | -9.91 % | 6 | 0 % | 3.5 % |
| Deuxième moitié | -2.71 % | +7.19 % | 9 | 56 % | 3.9 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 15 | 33 % | -60.36 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 264 € | 🟢 +3.14 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 266 € | 🔴 -5.70 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 265 € | 🟢 +2.50 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 264 € | 🟢 +1.34 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 265 € | 🟢 +0.35 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 250 € | 🔴 -15.36 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 276 € | 🔴 -4.93 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 281 € | 🔴 -8.95 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 280 € | 🟢 +2.39 € (+0.8 %) | rebond atteint |
| TESLA | Tendance | 30/10 08h | 03/11 20h | 289 € | 🔴 -9.75 € (-3.4 %) | stop-loss |
| APPLE | Tendance | 30/10 08h | 02/11 00h | 289 € | 🔴 -5.86 € (-2.0 %) | fin de tendance |
| APPLE | Tendance | 28/10 16h | 30/10 04h | 292 € | 🔴 -4.99 € (-1.7 %) | stop-loss |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 295 € | 🔴 -5.25 € (-1.8 %) | stop-loss |
| SP500 | Tendance | 13/10 20h | 14/10 12h | 301 € | 🔴 -4.14 € (-1.4 %) | stop-loss |
| AMAZON | Tendance | 14/10 04h | 14/10 08h | 300 € | 🔴 -5.15 € (-1.7 %) | stop-loss |
