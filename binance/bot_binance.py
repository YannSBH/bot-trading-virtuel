"""
Bot de trading VIRTUEL - version BINANCE.
Copie conforme du bot Kraken (mêmes stratégies, mêmes réglages, mêmes portefeuilles
Prudent et Audacieux, 1 000 € virtuels), mais avec les vrais prix Binance et les frais Binance.
Aucun ordre réel, aucun compte nécessaire : on lit seulement les prix publics.

Les fichiers de ce bot (etat.json, rapport.md…) sont rangés dans ce dossier « binance »,
séparés de ceux du bot Kraken.
"""

import json
import os
import sys
import time
import urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import bot  # noqa: E402  (le bot Kraken, réutilisé tel quel)

# ----------------------------------------------------------------------------
# RÉGLAGES PROPRES À BINANCE
# ----------------------------------------------------------------------------
PAIRES_BINANCE = {
    "BTC": "BTCEUR", "ETH": "ETHEUR", "SOL": "SOLEUR", "XRP": "XRPEUR",
    "ADA": "ADAEUR", "DOGE": "DOGEEUR", "LINK": "LINKEUR", "AVAX": "AVAXEUR",
    "DOT": "DOTEUR", "LTC": "LTCEUR",
    "OR": "PAXGUSDT",   # Pax Gold : pas de paire en euros sur Binance -> converti avec EUR/USDT
}
FRAIS_BINANCE = 0.001           # frais Binance "taker" par ordre (0,10 %)
FRAIS_EMPRUNT_BINANCE = 0.0002  # pari à la baisse : emprunt sur marge (estimation, comme pour Kraken)

# Serveur de prix publics de Binance (fonctionne aussi depuis les serveurs GitHub, situés aux USA)
SERVEURS = ["https://data-api.binance.vision", "https://api.binance.com"]

DOSSIER_BINANCE = os.path.dirname(os.path.abspath(__file__))


def _klines(symbole, limite=1000):
    derniere_erreur = None
    for serveur in SERVEURS:
        url = f"{serveur}/api/v3/klines?symbol={symbole}&interval=4h&limit={limite}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "bot-trading-virtuel"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            derniere_erreur = e
    raise RuntimeError(f"Binance {symbole}: {derniere_erreur}")


def _bougies(symbole):
    """Bougies 4 h fermées (1000 max ≈ 5,5 mois), au même format que le bot Kraken."""
    maintenant_ms = int(time.time() * 1000)
    return [
        {"t": int(l[0]) // 1000, "o": float(l[1]), "h": float(l[2]),
         "l": float(l[3]), "c": float(l[4])}
        for l in _klines(symbole)
        if int(l[6]) < maintenant_ms          # on retire la bougie pas encore fermée
    ]


def telecharger_binance(symbole):
    if not symbole.endswith("USDT"):
        return _bougies(symbole)
    # Actif coté en dollars (USDT) : on convertit chaque bougie en euros
    usd = _bougies(symbole)
    eur = {b["t"]: b["c"] for b in _bougies("EURUSDT")}   # 1 € = x USDT
    out = []
    for b in usd:
        taux = eur.get(b["t"])
        if taux:
            out.append({"t": b["t"], "o": b["o"] / taux, "h": b["h"] / taux,
                        "l": b["l"] / taux, "c": b["c"] / taux})
    return out


def configurer():
    """Branche le bot Kraken sur Binance et sur les fichiers de ce dossier."""
    bot.PAIRES = PAIRES_BINANCE
    bot.FRAIS = FRAIS_BINANCE
    bot.FRAIS_EMPRUNT = FRAIS_EMPRUNT_BINANCE
    bot.telecharger = telecharger_binance
    bot.DOSSIER = DOSSIER_BINANCE
    bot.F_ETAT = os.path.join(DOSSIER_BINANCE, "etat.json")
    bot.F_ETAT_AUDACIEUX = os.path.join(DOSSIER_BINANCE, "etat_audacieux.json")
    bot.F_RAPPORT = os.path.join(DOSSIER_BINANCE, "rapport.md")
    bot.F_COURBE = os.path.join(DOSSIER_BINANCE, "courbe.svg")
    bot.F_JOURNAL = os.path.join(DOSSIER_BINANCE, "journal.csv")
    bot.F_BACKTEST = os.path.join(DOSSIER_BINANCE, "backtest.md")
    bot.F_COURBE_BT = os.path.join(DOSSIER_BINANCE, "courbe_backtest.svg")
    return bot


if __name__ == "__main__":
    configurer()
    print("=== Bot BINANCE ===")
    bot.main()
