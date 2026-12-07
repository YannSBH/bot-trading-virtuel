"""
Bot de trading VIRTUEL - version ACTIONS.
Même bot que la crypto (mêmes stratégies, mêmes portefeuilles Prudent et Audacieux,
1 000 € virtuels), mais sur des actions et des indices américains.

Prix : les « xStocks » de Kraken (jetons adossés aux vraies actions), lus sur l'API
publique de Kraken, sans compte. Ils s'échangent 24 h/24, 7 j/7, donc les bougies
de 4 h n'ont pas de trou la nuit ni le week-end. Cotés en dollars : convertis en euros.

Différences avec le bot crypto :
  - pas d'indice Peur et Avidité (il ne concerne que la crypto) : mises neutres ;
  - les paris à la baisse restent testés en virtuel, mais en réel Kraken ne permet
    de les faire que sur quelques titres (ex. Apple, Google).

Aucun ordre réel. Les fichiers de ce bot sont rangés dans ce dossier « actions ».
"""

import json
import os
import sys
import urllib.request

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import bot  # noqa: E402  (le bot crypto, réutilisé tel quel)

# ----------------------------------------------------------------------------
# RÉGLAGES PROPRES AUX ACTIONS (tu peux en ajouter : voir la liste xStocks de Kraken)
# ----------------------------------------------------------------------------
PAIRES_ACTIONS = {
    "APPLE": "AAPLxUSD", "NVIDIA": "NVDAxUSD", "TESLA": "TSLAxUSD",
    "MICROSOFT": "MSFTxUSD", "AMAZON": "AMZNxUSD", "GOOGLE": "GOOGLxUSD",
    "META": "METAxUSD",
    "SP500": "SPYxUSD",    # ETF qui suit les 500 plus grandes entreprises américaines
    "NASDAQ": "QQQxUSD",    # ETF qui suit les 100 plus grosses valeurs tech
}
FRAIS_ACTIONS = 0.0026          # frais Kraken par ordre (prudence : même niveau que la crypto)
FRAIS_EMPRUNT_ACTIONS = 0.0002  # pari à la baisse : frais d'emprunt (estimation)

DOSSIER_ACTIONS = os.path.dirname(os.path.abspath(__file__))
_EURUSD = {}


def _ohlc(paire, classe=None):
    url = f"https://api.kraken.com/0/public/OHLC?pair={paire}&interval={bot.INTERVALLE_MIN}"
    if classe:
        url += f"&asset_class={classe}"
    req = urllib.request.Request(url, headers={"User-Agent": "bot-trading-virtuel"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("error"):
        raise RuntimeError(f"Kraken {paire}: {data['error']}")
    cle = [k for k in data["result"] if k != "last"][0]
    lignes = data["result"][cle][:-1]   # la dernière bougie n'est pas fermée
    return [{"t": int(l[0]), "o": float(l[1]), "h": float(l[2]),
             "l": float(l[3]), "c": float(l[4])} for l in lignes]


def taux_eurusd():
    """1 € = x $, bougie par bougie (chargé une seule fois)."""
    if not _EURUSD:
        _EURUSD.update({b["t"]: b["c"] for b in _ohlc("EURUSD")})
    return _EURUSD


def telecharger_actions(paire):
    usd = _ohlc(paire, "tokenized_asset")
    taux = taux_eurusd()
    dernier = None
    out = []
    for b in usd:
        x = taux.get(b["t"], dernier)
        if not x:
            continue
        dernier = x
        out.append({"t": b["t"], "o": b["o"] / x, "h": b["h"] / x,
                    "l": b["l"] / x, "c": b["c"] / x})
    return out


def configurer():
    """Branche le bot sur les actions et sur les fichiers de ce dossier."""
    bot.PAIRES = PAIRES_ACTIONS
    bot.TYPE_ACTIFS = "actions + indices US"
    # Réglages d'origine gardés : aucun réglage n'a été robuste sur les actions au calibrage
    bot.DUREE_MAX = 30
    bot.STRATEGIES_ACTIVES = set(bot.STRATEGIES)
    bot.FRAIS = FRAIS_ACTIONS
    bot.FRAIS_EMPRUNT = FRAIS_EMPRUNT_ACTIONS
    bot.telecharger = telecharger_actions
    bot.charger_peur = lambda: bot.PEUR_AVIDITE.clear()   # pas d'indice crypto ici
    bot.DOSSIER = DOSSIER_ACTIONS
    bot.F_ETAT = os.path.join(DOSSIER_ACTIONS, "etat.json")
    bot.F_ETAT_AUDACIEUX = os.path.join(DOSSIER_ACTIONS, "etat_audacieux.json")
    bot.F_RAPPORT = os.path.join(DOSSIER_ACTIONS, "rapport.md")
    bot.F_COURBE = os.path.join(DOSSIER_ACTIONS, "courbe.svg")
    bot.F_JOURNAL = os.path.join(DOSSIER_ACTIONS, "journal.csv")
    bot.F_BACKTEST = os.path.join(DOSSIER_ACTIONS, "backtest.md")
    bot.F_COURBE_BT = os.path.join(DOSSIER_ACTIONS, "courbe_backtest.svg")
    return bot


if __name__ == "__main__":
    configurer()
    print("=== Bot ACTIONS ===")
    bot.main()
