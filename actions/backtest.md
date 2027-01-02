# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les 85 derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte (50 % gardé) |
|---|---|---|---|
| Performance | **-3.32 %** | -5.74 % | -4.53 % |
| Valeur finale | 966.84 € | 942.61 € | 954.73 € |

10 trades · réussite 50 % · gain moyen -1.14 % par trade · chute max 4.0 %
Signaux repérés au total (avant filtre de probabilité) : 321

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
| Tendance | 1 | 0 % | -5.35 € |
| Cassure | 0 | 0 % | +0.00 € |
| Rebond | 9 | 56 % | -26.78 € |
| Tendance ↓ | 0 | 0 % | +0.00 € |
| Cassure ↓ | 0 | 0 % | +0.00 € |

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | -0.54 % | -13.47 % | 1 | 0 % | 0.5 % |
| Deuxième moitié | -2.81 % | +9.21 % | 9 | 56 % | 3.9 % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
| Paris à la hausse | 10 | 50 % | -32.13 € |
| Paris à la baisse | 0 | 0 % | +0.00 € |

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |
|---|---|---|---|---|---|---|
| APPLE | Rebond | 15/12 12h | 16/12 04h | 280 € | 🟢 +3.33 € (+1.2 %) | objectif |
| APPLE | Rebond | 14/12 16h | 15/12 08h | 282 € | 🔴 -6.04 € (-2.1 %) | stop-loss |
| MICROSOFT | Rebond | 14/12 20h | 15/12 04h | 281 € | 🟢 +2.66 € (+0.9 %) | objectif |
| GOOGLE | Rebond | 11/12 04h | 13/12 04h | 280 € | 🟢 +1.42 € (+0.5 %) | pas de rebond |
| TESLA | Rebond | 10/12 00h | 12/12 00h | 281 € | 🟢 +0.37 € (+0.1 %) | pas de rebond |
| TESLA | Rebond | 07/12 20h | 09/12 16h | 265 € | 🔴 -16.31 € (-6.2 %) | stop-loss |
| MICROSOFT | Rebond | 04/12 08h | 06/12 08h | 293 € | 🔴 -5.24 € (-1.8 %) | pas de rebond |
| MICROSOFT | Rebond | 03/12 16h | 04/12 04h | 299 € | 🔴 -9.51 € (-3.2 %) | stop-loss |
| META | Rebond | 21/11 20h | 23/11 00h | 298 € | 🟢 +2.54 € (+0.8 %) | rebond atteint |
| APPLE | Tendance | 27/10 08h | 28/10 12h | 301 € | 🔴 -5.35 € (-1.8 %) | stop-loss |
