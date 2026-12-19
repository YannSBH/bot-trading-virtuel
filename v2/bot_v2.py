"""
Bot de trading VIRTUEL - version V2 (prudence renforcée).
Mêmes stratégies et mêmes prix Kraken que la V1, mais gestion du risque durcie,
dans un dossier séparé pour ne pas fausser le test de 90 jours de la V1 :

  - position maximum : 20 % du portefeuille (contre ~32 % en V1) ;
  - exposition totale plafonnée à 45 % du portefeuille dans un même sens
    (les cryptos bougent ensemble : 4 paris à la baisse = 1 gros pari corrélé) ;
  - risque par trade : 1 % du capital (contre 1,5 % en V1) ;
  - la peur extrême n'augmente plus les mises (les rebonds violents arrivent
    justement après les paniques, mauvais moment pour grossir un pari à la baisse).

Aucun ordre réel. Les fichiers de ce bot sont rangés dans ce dossier « v2 ».
"""

import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import bot  # noqa: E402  (le bot V1, réutilisé avec des réglages durcis)

DOSSIER_V2 = os.path.dirname(os.path.abspath(__file__))


def configurer():
    """Branche le bot sur les réglages V2 et sur les fichiers de ce dossier."""
    bot.TYPE_ACTIFS = "cryptos + or — V2 prudence renforcée"
    bot.ETAT_VERSION = 201
    bot.RISQUE_BASE = 0.01            # 1 % de risque par trade
    bot.POSITION_BASE = 0.20          # 20 % du portefeuille par position au départ
    bot.POSITION_PLAFOND = 0.20       # jamais plus de 20 %, même si le portefeuille grandit
    bot.EXPOSITION_MAX_SENS = 0.45    # 45 % maximum dans un même sens (hausse ou baisse)
    bot.PEUR_AUGMENTE_MISES = False   # peur extrême : mises inchangées, pas de x1,25
    bot.DOSSIER = DOSSIER_V2
    bot.F_ETAT = os.path.join(DOSSIER_V2, "etat.json")
    bot.F_ETAT_AUDACIEUX = os.path.join(DOSSIER_V2, "etat_audacieux.json")
    bot.F_RAPPORT = os.path.join(DOSSIER_V2, "rapport.md")
    bot.F_COURBE = os.path.join(DOSSIER_V2, "courbe.svg")
    bot.F_JOURNAL = os.path.join(DOSSIER_V2, "journal.csv")
    bot.F_BACKTEST = os.path.join(DOSSIER_V2, "backtest.md")
    bot.F_COURBE_BT = os.path.join(DOSSIER_V2, "courbe_backtest.svg")
    return bot


if __name__ == "__main__":
    configurer()
    print("=== Bot V2 (prudence renforcée) ===")
    bot.main()
