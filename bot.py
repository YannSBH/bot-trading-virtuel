"""
Bot de trading VIRTUEL - crypto, rythme moyen (bougies de 4 h).
Aucun ordre réel : tout est simulé avec les vrais prix Kraken (publics, sans compte).

Chaque exécution :
  1. récupère les bougies 4 h de 10 cryptos + l'or (en euros) ;
  2. traite les bougies fermées depuis la dernière exécution ;
  3. ouvre / ferme des positions virtuelles, à la hausse (« tendance », « cassure », « rebond »)
     et à la baisse (« tendance ↓ », « cassure ↓ »), avec des mises ajustées selon
     l'indice Peur et Avidité ;
  4. écrit rapport.md, courbe.svg, journal.csv, etat.json ;
  5. refait un test historique sur ~4 mois (backtest.md).
"""

import csv
import json
import math
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

# ----------------------------------------------------------------------------
# RÉGLAGES (tu peux les modifier)
# ----------------------------------------------------------------------------
PAIRES = {
    "BTC": "XBTEUR", "ETH": "ETHEUR", "SOL": "SOLEUR", "XRP": "XRPEUR",
    "ADA": "ADAEUR", "DOGE": "XDGEUR", "LINK": "LINKEUR", "AVAX": "AVAXEUR",
    "DOT": "DOTEUR", "LTC": "LTCEUR",
    "OR": "PAXGEUR",   # Pax Gold : 1 jeton = 1 once d'or réelle, échangé sur Kraken
}
STRATEGIES = {"tendance": "Tendance", "cassure": "Cassure", "rebond": "Rebond",
              "tendance_baisse": "Tendance ↓", "cassure_baisse": "Cassure ↓"}
TYPE_ACTIFS = "cryptos + or"    # texte affiché dans le rapport et le tableau de bord
BAISSE = {"tendance_baisse", "cassure_baisse"}   # paris à la baisse (vente à découvert)
STRATEGIES_ACTIVES = set(STRATEGIES) - {"rebond"}   # « rebond » retiré : perdant au calibrage du 06/12/2026
PART_GARDEE = 0.5              # portefeuille « Mixte » : 50 % acheté et gardé + 50 % confié au bot
MAX_POSITIONS = 4              # 4 paris ouverts maximum en même temps
ETAT_VERSION = 3               # change de version = nouveau départ à 1 000 €
INTERVALLE_MIN = 240           # bougies de 4 h = rythme moyen
CAPITAL_INITIAL = 1000.0       # euros virtuels
FRAIS = 0.0026                 # frais Kraken "taker" par ordre (0,26 %)
GLISSEMENT = 0.001             # écart de prix défavorable par ordre (0,1 %)
FRAIS_EMPRUNT = 0.0002         # pari à la baisse : frais d'emprunt Kraken (0,02 % à l'ouverture + 0,02 % toutes les 4 h)
RISQUE_BASE = 0.015           # perte max acceptée par trade au départ : 1,5 % du capital
POSITION_BASE = 0.30           # taille max d'une position au départ : 30 % du capital
POSITION_PLAFOND = 0.50        # plafond absolu d'une position (la V2 le baisse à 20 %)
EXPOSITION_MAX_SENS = None     # plafond d'exposition dans un même sens (V2 : 45 % ; None = pas de plafond, V1)
PEUR_AUGMENTE_MISES = True     # V1 : peur extrême = mises x1,25 ; V2 : jamais d'augmentation
MULT_MIN, MULT_MAX = 0.5, 2.0  # la mise grandit avec le portefeuille, jusqu'à x2 (et se réduit après des pertes)
STOP_ATR = 2.0                 # stop-loss à 2 x la volatilité moyenne (ATR)
OBJECTIF_ATR = 4.0             # objectif de gain à 4 x l'ATR (gain visé = 2 x risque)
DUREE_MAX = 60                 # sortie forcée après 60 bougies (10 jours) — calibrage du 06/12/2026
DUREE_REBOND = 12              # un rebond doit arriver en 12 bougies (2 jours) maximum
MIN_HISTORIQUE = 8             # nb minimum de signaux passés pour oser estimer une probabilité
ESPERANCE_MIN = 0.001          # on n'engage que si le gain moyen attendu > +0,1 % par trade
CHAUFFE = 210                  # bougies nécessaires au calcul des moyennes (EMA 200)

# Portefeuille « Audacieux » : parie sur TOUS les signaux, sans filtre de probabilité
MISE_AUDACIEUX = 0.10          # mise fixe : 10 % du portefeuille par pari
MAX_POSITIONS_AUDACIEUX = 8    # 8 paris ouverts maximum en même temps

FUSEAU = timezone(timedelta(hours=-4))   # heure de Guadeloupe / Saint-Barth
DOSSIER = os.path.dirname(os.path.abspath(__file__))
F_ETAT = os.path.join(DOSSIER, "etat.json")
F_ETAT_AUDACIEUX = os.path.join(DOSSIER, "etat_audacieux.json")
F_RAPPORT = os.path.join(DOSSIER, "rapport.md")
F_COURBE = os.path.join(DOSSIER, "courbe.svg")
F_JOURNAL = os.path.join(DOSSIER, "journal.csv")
F_BACKTEST = os.path.join(DOSSIER, "backtest.md")
F_COURBE_BT = os.path.join(DOSSIER, "courbe_backtest.svg")


# ----------------------------------------------------------------------------
# DONNÉES
# ----------------------------------------------------------------------------
def telecharger(paire):
    """Bougies 4 h Kraken (720 max ≈ 4 mois). Retire la bougie en cours."""
    url = f"https://api.kraken.com/0/public/OHLC?pair={paire}&interval={INTERVALLE_MIN}"
    req = urllib.request.Request(url, headers={"User-Agent": "bot-trading-virtuel"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("error"):
        raise RuntimeError(f"Kraken {paire}: {data['error']}")
    cle = [k for k in data["result"] if k != "last"][0]
    lignes = data["result"][cle][:-1]   # la dernière bougie n'est pas fermée
    return [
        {"t": int(l[0]), "o": float(l[1]), "h": float(l[2]),
         "l": float(l[3]), "c": float(l[4])}
        for l in lignes
    ]


# Indice Peur et Avidité (alternative.me, gratuit) : jour -> valeur 0..100
PEUR_AVIDITE = {}


def charger_peur():
    """Historique complet de l'indice. En cas d'erreur : neutre, le bot continue."""
    global PEUR_AVIDITE
    try:
        req = urllib.request.Request("https://api.alternative.me/fng/?limit=0&format=json",
                                     headers={"User-Agent": "bot-trading-virtuel"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)["data"]
        PEUR_AVIDITE = {int(x["timestamp"]) // 86400: int(x["value"]) for x in data}
    except Exception as e:
        print(f"⚠️ Indice Peur et Avidité indisponible : {e}")
        PEUR_AVIDITE = {}


def indice_peur(t):
    jour = t // 86400
    return PEUR_AVIDITE.get(jour, PEUR_AVIDITE.get(jour - 1))


def libelle_peur(v):
    if v is None:
        return "indisponible"
    return ("Peur extrême" if v <= 25 else "Peur" if v < 45 else "Neutre" if v <= 55
            else "Avidité" if v < 75 else "Avidité extrême")


def multiplicateur_peur(v):
    """Peur extrême : on mise un peu plus. Avidité extrême : un peu moins."""
    if v is None:
        return 1.0
    if v <= 25:
        return 1.25 if PEUR_AUGMENTE_MISES else 1.0
    return 0.75 if v >= 75 else 1.0


def charger_donnees(source=None):
    """Télécharge toutes les paires ; une paire en erreur est ignorée sans bloquer le bot."""
    if source is None:
        charger_peur()
    source = source or telecharger
    donnees = {}
    for a, p in PAIRES.items():
        try:
            b = source(p)
            if len(b) > CHAUFFE + 10:
                donnees[a] = preparer(b)
        except Exception as e:
            print(f"⚠️ {a} ignoré : {e}")
    if not donnees:
        raise RuntimeError("Aucun prix récupéré")
    return donnees


# ----------------------------------------------------------------------------
# INDICATEURS
# ----------------------------------------------------------------------------
def ema(valeurs, n):
    k = 2 / (n + 1)
    out, m = [], None
    for v in valeurs:
        m = v if m is None else v * k + m * (1 - k)
        out.append(m)
    return out


def rsi(closes, n=14):
    out = [50.0] * len(closes)
    gain = perte = 0.0
    for i in range(1, len(closes)):
        d = closes[i] - closes[i - 1]
        g, p = max(d, 0), max(-d, 0)
        if i <= n:
            gain += g / n
            perte += p / n
        else:
            gain = (gain * (n - 1) + g) / n
            perte = (perte * (n - 1) + p) / n
        if i >= n:
            out[i] = 100.0 if perte == 0 else 100 - 100 / (1 + gain / perte)
    return out


def atr(bougies, n=14):
    out, m = [], None
    for i, b in enumerate(bougies):
        tr = b["h"] - b["l"] if i == 0 else max(
            b["h"] - b["l"],
            abs(b["h"] - bougies[i - 1]["c"]),
            abs(b["l"] - bougies[i - 1]["c"]))
        m = tr if m is None else (m * (n - 1) + tr) / n
        out.append(m)
    return out


def preparer(bougies):
    c = [b["c"] for b in bougies]
    n = len(bougies)
    # plus haut des 20 bougies précédentes et largeur de cette zone (calme ou agitée)
    haut20, bas20, largeur = [None] * n, [None] * n, [None] * n
    for i in range(20, n):
        fen = bougies[i - 20:i]
        h = max(x["h"] for x in fen)
        l = min(x["l"] for x in fen)
        haut20[i] = h
        bas20[i] = l
        largeur[i] = (h - l) / c[i - 1]
    calme = [False] * n
    for i in range(120, n):
        hist = sorted(x for x in largeur[i - 100:i] if x is not None)
        calme[i] = largeur[i] is not None and largeur[i] <= hist[len(hist) // 3]
    return {
        "b": bougies, "c": c,
        "e20": ema(c, 20), "e50": ema(c, 50), "e200": ema(c, 200),
        "rsi": rsi(c), "atr": atr(bougies), "haut20": haut20, "bas20": bas20, "calme": calme,
        "idx": {b["t"]: i for i, b in enumerate(bougies)},
    }


# ----------------------------------------------------------------------------
# STRATÉGIE
# ----------------------------------------------------------------------------
def signal_tendance(d, i):
    """Tendance haussière nette + fin de repli (le RSI repasse au-dessus de 50)."""
    tendance = d["e20"][i] > d["e50"][i] > d["e200"][i] and d["c"][i] > d["e50"][i]
    reprise = d["rsi"][i - 1] < 50 <= d["rsi"][i] <= 70
    return tendance and reprise


def signal_cassure(d, i):
    """Après une période calme, le prix casse par le haut le plus haut des 20 dernières bougies."""
    return (d["calme"][i - 1] and d["haut20"][i] is not None
            and d["c"][i] > d["haut20"][i] and d["c"][i - 1] <= d["haut20"][i - 1]
            and d["c"][i] > d["e200"][i])


def signal_rebond(d, i):
    """Chute trop forte et trop rapide (RSI sous 25, prix très loin sous sa moyenne)
    puis premier signe de reprise : on parie sur un rebond technique."""
    return (d["rsi"][i - 1] < 25 and d["rsi"][i] > d["rsi"][i - 1]
            and d["c"][i] < d["e20"][i] - 2 * d["atr"][i])


def signal_tendance_baisse(d, i):
    """Miroir de « tendance » : baisse nette + fin d'un petit rebond (le RSI repasse sous 50)."""
    baisse = d["e20"][i] < d["e50"][i] < d["e200"][i] and d["c"][i] < d["e50"][i]
    rechute = d["rsi"][i - 1] > 50 >= d["rsi"][i] >= 30
    return baisse and rechute


def signal_cassure_baisse(d, i):
    """Miroir de « cassure » : après une période calme, le prix casse par le bas."""
    return (d["calme"][i - 1] and d["bas20"][i] is not None
            and d["c"][i] < d["bas20"][i] and d["c"][i - 1] >= d["bas20"][i - 1]
            and d["c"][i] < d["e200"][i])


def signal(d, i):
    """Renvoie le nom de la stratégie qui donne un signal, sinon None
    (seulement parmi les stratégies autorisées dans STRATEGIES_ACTIVES)."""
    if i < CHAUFFE:
        return None
    for nom, test in (("tendance", signal_tendance), ("cassure", signal_cassure),
                      ("rebond", signal_rebond), ("tendance_baisse", signal_tendance_baisse),
                      ("cassure_baisse", signal_cassure_baisse)):
        if nom in STRATEGIES_ACTIVES and test(d, i):
            return nom
    return None


def niveaux(d, i, strategie="tendance"):
    entree = d["c"][i]
    a = d["atr"][i]
    if strategie == "rebond":
        return entree - 2.5 * a, entree + 3 * a
    if strategie in BAISSE:                 # à la baisse : stop au-dessus, objectif en dessous
        return entree + STOP_ATR * a, entree - OBJECTIF_ATR * a
    return entree - STOP_ATR * a, entree + OBJECTIF_ATR * a


def verifier_sortie(d, j, stop, objectif, age, strategie="tendance"):
    """Renvoie (prix_sortie, raison) si la position doit être fermée à la bougie j."""
    b = d["b"][j]
    if strategie in BAISSE:
        if b["h"] >= stop:                  # prudence : le stop passe avant l'objectif
            return max(stop, b["o"]), "stop-loss"
        if b["l"] <= objectif:
            return min(objectif, b["o"]), "objectif"
        if strategie == "tendance_baisse" and d["e20"][j] > d["e50"][j]:
            return b["c"], "fin de baisse"
        if strategie == "cassure_baisse" and age >= 6 and d["c"][j] > d["e20"][j]:
            return b["c"], "cassure ratée"
        if age >= DUREE_MAX:
            return b["c"], "durée max"
        return None
    if b["l"] <= stop:                      # prudence : le stop passe avant l'objectif
        return min(stop, b["o"]), "stop-loss"
    if b["h"] >= objectif:
        return max(objectif, b["o"]), "objectif"
    if strategie == "tendance" and d["e20"][j] < d["e50"][j]:
        return b["c"], "fin de tendance"
    if strategie == "cassure" and age >= 6 and d["c"][j] < d["e20"][j]:
        return b["c"], "cassure ratée"
    if strategie == "rebond" and b["c"] >= d["e20"][j]:
        return b["c"], "rebond atteint"
    if strategie == "rebond" and age >= DUREE_REBOND:
        return b["c"], "pas de rebond"
    if age >= DUREE_MAX:
        return b["c"], "durée max"
    return None


def cout_aller_retour():
    return 2 * (FRAIS + GLISSEMENT)


def issues_signaux(donnees):
    """Pour chaque signal historique : rendement net et date de résolution."""
    issues = []
    for actif, d in donnees.items():
        n = len(d["b"])
        for i in range(CHAUFFE, n - 1):
            strat = signal(d, i)
            if not strat:
                continue
            stop, obj = niveaux(d, i, strat)
            for j in range(i + 1, n):
                s = verifier_sortie(d, j, stop, obj, j - i, strat)
                if s:
                    if strat in BAISSE:
                        r = (1 - s[0] / d["c"][i] - cout_aller_retour()
                             - FRAIS_EMPRUNT * (j - i + 1))
                    else:
                        r = s[0] / d["c"][i] - 1 - cout_aller_retour()
                    issues.append({"actif": actif, "strategie": strat, "t_signal": d["b"][i]["t"],
                                   "t_fin": d["b"][j]["t"], "r": r})
                    break
    return issues


def estimer(issues, t_decision, strategie):
    """Probabilité de gain et espérance de CETTE stratégie, à partir des seuls signaux
    déjà terminés avant la décision (aucune triche avec le futur)."""
    passes = [x["r"] for x in issues if x["t_fin"] < t_decision and x["strategie"] == strategie]
    n = len(passes)
    if n < MIN_HISTORIQUE:
        return {"n": n, "ok": False, "raison": "historique insuffisant"}
    gains = [r for r in passes if r > 0]
    pertes = [-r for r in passes if r <= 0]
    p = (len(gains) + 1) / (n + 2)                       # lissage prudent
    g = sum(gains) / len(gains) if gains else 0.0
    l = sum(pertes) / len(pertes) if pertes else 0.001
    esperance = p * g - (1 - p) * l
    kelly = p - (1 - p) / (g / l) if g > 0 else -1
    ok = esperance > ESPERANCE_MIN and kelly > 0
    return {"n": n, "p": p, "g": g, "l": l, "esperance": esperance,
            "kelly": kelly, "ok": ok,
            "raison": "feu vert" if ok else "espérance négative" if esperance <= 0 else "gain attendu trop faible"}


def niveau_mise(capital):
    """Plus le portefeuille grandit, plus le pourcentage misé augmente (et inversement)."""
    mult = min(MULT_MAX, max(MULT_MIN, capital / CAPITAL_INITIAL))
    return mult, RISQUE_BASE * mult, min(POSITION_PLAFOND, POSITION_BASE * mult)


def taille_position(capital, liquidites, prix, stop, est, mult_peur=1.0):
    """Mise = quart de Kelly, plafonnée par le niveau de mise du moment,
    puis ajustée selon l'humeur du marché (Peur et Avidité)."""
    _, risque_max, position_max = niveau_mise(capital)
    risque = min(risque_max, est["kelly"] / 4) * mult_peur
    position_max = min(POSITION_PLAFOND, position_max * mult_peur)
    if risque <= 0:
        return 0.0
    distance = abs(prix - stop) / prix
    valeur = capital * risque / max(distance, 0.005)
    valeur = min(valeur, capital * position_max, liquidites / (1 + FRAIS + GLISSEMENT))
    return valeur if valeur >= 10 else 0.0


# ----------------------------------------------------------------------------
# MOTEUR (le même pour le direct et le test historique)
# ----------------------------------------------------------------------------
def etat_neuf(t0, donnees):
    return {
        "liquidites": CAPITAL_INITIAL, "positions": {}, "trades": [],
        "courbe": [], "dernier_t": t0, "debut_t": t0,
        "prix_debut": {a: d["c"][d["idx"][t0]] if t0 in d["idx"] else d["c"][-1]
                       for a, d in donnees.items()},
        "decisions": [], "version": ETAT_VERSION,
    }


def est_baisse(pos):
    return pos.get("strategie") in BAISSE


def valeur_position(pos, prix):
    """Ce que vaut la position au prix donné (avant frais de sortie)."""
    if est_baisse(pos):
        # mise bloquée en garantie + gain si le prix a baissé (perte s'il a monté)
        mise = pos["quantite"] * pos["entree"]   # garantie bloquée (les frais d'entrée sont perdus)
        return mise + pos["quantite"] * (pos["entree"] - prix) - pos.get("frais_emprunt", 0)
    return pos["quantite"] * prix


def latent(pos, prix):
    """Gain ou perte en cours si on fermait maintenant, frais de sortie compris."""
    if est_baisse(pos):
        return valeur_position(pos, prix) - pos["quantite"] * prix * FRAIS - pos["cout"]
    return pos["quantite"] * prix * (1 - FRAIS) - pos["cout"]


def valeur_totale(etat, donnees, t):
    v = etat["liquidites"]
    for a, pos in etat["positions"].items():
        d = donnees.get(a)
        i = d["idx"].get(t) if d else None
        prix = d["c"][i] if i is not None else pos.get("dernier_prix", pos["entree"])
        pos["dernier_prix"] = prix
        v += valeur_position(pos, prix)
    return v


def acheter_et_garder(etat, donnees, t):
    parts = []
    for a, d in donnees.items():
        i = d["idx"].get(t)
        if i is not None and etat["prix_debut"].get(a):
            parts.append(d["c"][i] / etat["prix_debut"][a])
    return CAPITAL_INITIAL * (sum(parts) / len(parts)) if parts else CAPITAL_INITIAL


def avancer(etat, donnees, issues, audacieux=False, t_fin=None):
    """Traite toutes les bougies fermées après etat['dernier_t'] (et jusqu'à t_fin si donné).
    audacieux=True : parie sur tous les signaux, mise fixe, sans filtre de probabilité."""
    max_pos = MAX_POSITIONS_AUDACIEUX if audacieux else MAX_POSITIONS
    temps = sorted({b["t"] for d in donnees.values() for b in d["b"]
                    if b["t"] > etat["dernier_t"] and (t_fin is None or b["t"] <= t_fin)})
    for t in temps:
        # 1) sorties
        for a in list(etat["positions"]):
            d = donnees.get(a)
            j = d["idx"].get(t) if d else None
            if j is None:
                continue
            pos = etat["positions"][a]
            pos["age"] += 1
            if est_baisse(pos):
                pos["frais_emprunt"] = pos.get("frais_emprunt", 0) + FRAIS_EMPRUNT * pos["quantite"] * pos["entree"]
            s = verifier_sortie(d, j, pos["stop"], pos["objectif"], pos["age"], pos["strategie"])
            if s:
                if est_baisse(pos):
                    prix = s[0] * (1 + GLISSEMENT)          # on rachète un peu plus cher
                    net = valeur_position(pos, prix) - pos["quantite"] * prix * FRAIS
                else:
                    prix = s[0] * (1 - GLISSEMENT)
                    net = pos["quantite"] * prix * (1 - FRAIS)
                etat["liquidites"] += net
                res = net - pos["cout"]
                etat["trades"].append({
                    "actif": a, "strategie": pos["strategie"], "ouverture": pos["t"], "fermeture": t,
                    "prix_entree": round(pos["entree"], 4), "prix_sortie": round(s[0], 4),
                    "mise": round(pos["cout"], 2), "resultat": round(res, 2),
                    "resultat_pct": round(100 * res / pos["cout"], 2), "raison": s[1],
                })
                del etat["positions"][a]
        # 2) entrées
        capital = valeur_totale(etat, donnees, t)
        for a, d in donnees.items():
            i = d["idx"].get(t)
            if i is None or a in etat["positions"]:
                continue
            strat = signal(d, i)
            if not strat:
                continue
            est = estimer(issues, t, strat)
            peur = indice_peur(t)
            decision = {"t": t, "actif": a, "strategie": strat, "n": est["n"], "raison": est["raison"],
                        "peur": peur}
            if est.get("p") is not None:
                decision.update(p=round(est["p"], 3), esperance=round(est["esperance"], 4))
            feu_vert = est["ok"] or audacieux
            if audacieux:
                decision["raison"] = "audacieux : on parie"
            if feu_vert and len(etat["positions"]) >= max_pos:
                decision["raison"] = f"déjà {max_pos} paris ouverts"
            elif feu_vert:
                stop, obj = niveaux(d, i, strat)
                if audacieux:
                    valeur = min(capital * MISE_AUDACIEUX, etat["liquidites"] / (1 + FRAIS + GLISSEMENT))
                    valeur = valeur if valeur >= 10 else 0.0
                else:
                    valeur = taille_position(capital, etat["liquidites"], d["c"][i], stop, est,
                                             multiplicateur_peur(peur))
                if valeur > 0 and EXPOSITION_MAX_SENS is not None and not audacieux:
                    # Plafond d'exposition dans un même sens : les cryptos bougent
                    # souvent ensemble, 4 paris à la baisse = un seul gros pari corrélé.
                    sens_baisse = strat in BAISSE
                    exposition = sum(p["cout"] for p in etat["positions"].values()
                                     if (p.get("strategie") in BAISSE) == sens_baisse)
                    reste = capital * EXPOSITION_MAX_SENS - exposition
                    valeur = min(valeur, max(reste, 0.0) / (1 + FRAIS + GLISSEMENT))
                    if valeur < 10:
                        decision["raison"] = "plafond d'exposition atteint"
                if valeur >= 10:
                    baisse = strat in BAISSE
                    prix = d["c"][i] * (1 - GLISSEMENT if baisse else 1 + GLISSEMENT)
                    cout = valeur * (1 + FRAIS + (FRAIS_EMPRUNT if baisse else 0))
                    etat["liquidites"] -= cout
                    etat["positions"][a] = {
                        "t": t, "entree": prix, "quantite": valeur / prix, "cout": cout,
                        "stop": stop, "objectif": obj, "age": 0, "strategie": strat,
                        "p": est.get("p"), "esperance": est.get("esperance"),
                    }
                    decision["mise"] = round(cout, 2)
                elif "plafond" not in decision["raison"]:
                    decision["raison"] = "mise trop faible"
            etat["decisions"].append(decision)
        etat["decisions"] = etat["decisions"][-50:]
        # 3) suivi de la courbe
        etat["courbe"].append([t, round(valeur_totale(etat, donnees, t), 2),
                               round(acheter_et_garder(etat, donnees, t), 2)])
        etat["dernier_t"] = t
    return etat


# ----------------------------------------------------------------------------
# RADAR ET ANALYSE AUTOMATIQUE
# ----------------------------------------------------------------------------
def variation(d, n):
    """Variation en % sur les n dernières bougies."""
    c = d["c"]
    return 100 * (c[-1] / c[-1 - n] - 1) if len(c) > n else 0.0


def radar(donnees):
    """Pour chaque actif : tendance, force (RSI), et à quel point il est proche d'un signal."""
    out = []
    for a, d in donnees.items():
        i = len(d["c"]) - 1
        e20, e50, e200, r = d["e20"][i], d["e50"][i], d["e200"][i], d["rsi"][i]
        if e20 > e50 > e200:
            tendance = "hausse"
        elif e20 < e50 < e200:
            tendance = "baisse"
        else:
            tendance = "indécise"
        # proximité : 0 = rien en vue, 100 = signal imminent
        if tendance == "hausse":
            proche = max(0, 100 - 6 * abs(r - 50))
            piste = ("Tendance : attend un petit repli puis une reprise" if r >= 50
                     else "Tendance : en repli, signal si le RSI repasse au-dessus de 50")
        elif tendance == "baisse":
            proche = max(0, 100 - 6 * abs(r - 50))
            piste = ("Tendance ↓ : attend un petit rebond puis une rechute" if r <= 50
                     else "Tendance ↓ : en rebond, signal si le RSI repasse sous 50")
        elif r < 32 and "rebond" in STRATEGIES_ACTIVES:
            proche = max(0, 100 - 8 * (r - 25)) if r >= 25 else 90
            piste = "Rebond : forte chute, signal au premier signe de reprise"
        elif d["calme"][i]:
            h, l, c = d["haut20"][i], d["bas20"][i], d["c"][i]
            ecart = min(abs(h - c), abs(c - l)) / c * 100
            proche = max(0, 100 - 25 * ecart)
            piste = "Cassure : marché calme, signal s'il sort de sa zone"
        else:
            proche = 0
            piste = "Rien en vue : marché hésitant"
        out.append({"actif": a, "prix": d["c"][-1], "var24h": variation(d, 6), "tendance": tendance,
                    "rsi": r, "proche": round(proche), "piste": piste})
    return sorted(out, key=lambda x: -x["proche"])


def analyse_auto(donnees, etat, etat_aud):
    """Petit commentaire en français, régénéré à chaque passage."""
    rad = radar(donnees)
    v24 = sum(x["var24h"] for x in rad) / len(rad)
    v7 = sum(variation(d, 42) for d in donnees.values()) / len(donnees)
    nh = sum(x["tendance"] == "hausse" for x in rad)
    nb = sum(x["tendance"] == "baisse" for x in rad)
    phrases = []
    sens = "monte" if v24 > 0.5 else "baisse" if v24 < -0.5 else "stagne"
    phrases.append(f"Sur 24 h, le marché {sens} ({v24:+.1f} % en moyenne), {v7:+.1f} % sur 7 jours.")
    if nh > len(rad) / 2:
        phrases.append(f"{nh} actifs sur {len(rad)} sont en tendance haussière : terrain favorable aux paris à la hausse.")
    elif nb > len(rad) / 2:
        phrases.append(f"{nb} actifs sur {len(rad)} sont en tendance baissière : terrain favorable aux paris à la baisse.")
    else:
        phrases.append(f"Pas de direction claire ({nh} en hausse, {nb} en baisse, {len(rad) - nh - nb} indécis) : "
                       "les signaux sont rares, c'est normal.")
    fng = indice_peur(etat["dernier_t"])
    if fng is not None:
        conseil = (" Historiquement, ces périodes de panique précèdent souvent des rebonds." if fng <= 25
                   else " L'euphorie précède souvent des corrections : prudence." if fng >= 75 else "")
        phrases.append(f"Humeur du marché : {fng}/100 ({libelle_peur(fng).lower()}).{conseil}")
    for nom, e in (("Prudent", etat), ("Audacieux", etat_aud)):
        if e is None:
            continue
        recents = [x for x in e["decisions"] if x["t"] > e["dernier_t"] - 86400]
        mises = [x for x in recents if "mise" in x]
        if mises:
            phrases.append(f"{nom} : {len(mises)} pari(s) ouvert(s) ces dernières 24 h "
                           f"({', '.join(x['actif'] + ' ' + STRATEGIES[x['strategie']] for x in mises[:3])}).")
        elif recents:
            phrases.append(f"{nom} : {len(recents)} signal(aux) analysé(s) en 24 h, aucun pari.")
    s, sa = stats(etat), (stats(etat_aud) if etat_aud else None)
    if sa and (s["nb"] + sa["nb"]) > 0:
        meilleur = "Audacieux" if sa["perf"] > s["perf"] else "Prudent" if s["perf"] > sa["perf"] else "personne"
        phrases.append(f"Score : Prudent {s['perf']:+.1f} %, Audacieux {sa['perf']:+.1f} %, "
                       f"acheter et garder {s['perf_bh']:+.1f} %, Mixte {s['perf_mixte']:+.1f} %. En tête : {meilleur}.")
    top = rad[0]
    if top["proche"] >= 40:
        phrases.append(f"À surveiller : {top['actif']} ({top['piste'].split(' :')[0]}).")
    import re
    return re.sub(r"(\d)\.(\d)", r"\1,\2", " ".join(phrases))   # décimales à la française


# ----------------------------------------------------------------------------
# STATISTIQUES ET RAPPORTS
# ----------------------------------------------------------------------------
def date(t):
    return datetime.fromtimestamp(t, FUSEAU).strftime("%d/%m %Hh")


def stats_strategies(trades):
    """Résultats séparés par stratégie."""
    out = {}
    for k, nom in STRATEGIES.items():
        tr = [x for x in trades if x.get("strategie") == k]
        out[k] = {
            "nom": nom, "nb": len(tr),
            "reussite": 100 * sum(x["resultat"] > 0 for x in tr) / len(tr) if tr else 0,
            "gains": sum(x["resultat"] for x in tr),
            "gain_moy": sum(x["resultat_pct"] for x in tr) / len(tr) if tr else 0,
        }
    return out


def dernier_prix(donnees, a, pos):
    d = donnees.get(a)
    return d["c"][-1] if d else pos.get("dernier_prix", pos["entree"])


def stats(etat):
    tr = etat["trades"]
    courbe = etat["courbe"]
    fin = courbe[-1][1] if courbe else CAPITAL_INITIAL
    bh = courbe[-1][2] if courbe else CAPITAL_INITIAL
    pic, dd = CAPITAL_INITIAL, 0.0
    for _, v, _ in courbe:
        pic = max(pic, v)
        dd = max(dd, 1 - v / pic)
    gagnants = [x for x in tr if x["resultat"] > 0]
    jours = (etat["dernier_t"] - etat["debut_t"]) / 86400
    return {
        "valeur": fin, "perf": 100 * (fin / CAPITAL_INITIAL - 1),
        "bh": bh, "perf_bh": 100 * (bh / CAPITAL_INITIAL - 1),
        "nb": len(tr), "reussite": 100 * len(gagnants) / len(tr) if tr else 0,
        "gain_moy": sum(x["resultat_pct"] for x in tr) / len(tr) if tr else 0,
        "dd": 100 * dd, "jours": jours,
        # Mixte : une part achetée et gardée (profite des hausses), le reste confié au bot
        "perf_mixte": 100 * ((PART_GARDEE * bh + (1 - PART_GARDEE) * fin) / CAPITAL_INITIAL - 1),
    }


def svg_courbe(courbe, titre):
    L, H, m = 640, 260, 36
    if len(courbe) < 2:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{L}" height="60"><text x="10" y="35" font-family="sans-serif" font-size="14">{titre} : pas encore assez de données</text></svg>'
    vals = [v for _, a, b in courbe for v in (a, b)] + [CAPITAL_INITIAL]
    lo, hi = min(vals), max(vals)
    hi = hi if hi > lo else lo + 1
    t0, t1 = courbe[0][0], courbe[-1][0]
    X = lambda t: m + (L - 2 * m) * (t - t0) / max(t1 - t0, 1)
    Y = lambda v: H - m - (H - 2 * m) * (v - lo) / (hi - lo)
    pts = lambda k: " ".join(f"{X(r[0]):.1f},{Y(r[k]):.1f}" for r in courbe)
    y0 = Y(CAPITAL_INITIAL)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{L}" height="{H}" viewBox="0 0 {L} {H}" font-family="sans-serif" font-size="12">
<rect width="{L}" height="{H}" fill="#ffffff"/>
<text x="{m}" y="20" font-size="14" font-weight="bold" fill="#222">{titre}</text>
<line x1="{m}" y1="{y0:.1f}" x2="{L - m}" y2="{y0:.1f}" stroke="#bbb" stroke-dasharray="4 4"/>
<text x="{L - m}" y="{y0 - 4:.1f}" text-anchor="end" fill="#888">{CAPITAL_INITIAL:.0f} €</text>
<polyline points="{pts(2)}" fill="none" stroke="#9aa0a6" stroke-width="2"/>
<polyline points="{pts(1)}" fill="none" stroke="#1a73e8" stroke-width="2.5"/>
<text x="{m}" y="{H - 10}" fill="#1a73e8">━ Bot</text>
<text x="{m + 70}" y="{H - 10}" fill="#9aa0a6">━ Acheter et garder</text>
<text x="{L - m}" y="{H - 10}" text-anchor="end" fill="#888">{date(t0)} → {date(t1)}</text>
<text x="4" y="{Y(hi) + 4:.1f}" fill="#888">{hi:.0f}</text>
<text x="4" y="{Y(lo) + 4:.1f}" fill="#888">{lo:.0f}</text>
</svg>'''


def tableau_trades(trades, n=15):
    if not trades:
        return "_Aucun trade terminé pour l'instant._\n"
    lignes = ["| Actif | Stratégie | Ouvert | Fermé | Mise | Résultat | Raison |",
              "|---|---|---|---|---|---|---|"]
    for x in reversed(trades[-n:]):
        signe = "🟢" if x["resultat"] > 0 else "🔴"
        lignes.append(f"| {x['actif']} | {STRATEGIES.get(x.get('strategie'), '–')} | {date(x['ouverture'])} | {date(x['fermeture'])} | "
                      f"{x['mise']:.0f} € | {signe} {x['resultat']:+.2f} € ({x['resultat_pct']:+.1f} %) | {x['raison']} |")
    return "\n".join(lignes) + "\n"


# Critères pour passer en argent réel (les mêmes dans le rapport et sur le tableau de bord)
REEL_JOURS = 90                # au moins 3 mois de test en direct
REEL_TRADES = 30               # au moins 30 paris terminés
REEL_CHUTE_MAX = 15            # jamais plus de 15 % de perte depuis le plus haut


def conditions_reel(s, sb=None):
    """Liste de (ok, critère, valeur). sb = stats du test historique, pour vérifier
    que le direct ressemble au test (sinon le bot est peut-être « sur-ajusté » au passé)."""
    c = [
        (s["jours"] >= REEL_JOURS, f"{REEL_JOURS} jours de test en direct", f"{s['jours']:.0f} j"),
        (s["nb"] >= REEL_TRADES, f"{REEL_TRADES} paris terminés", str(s["nb"])),
        (s["perf"] > s["perf_bh"], "Bat « acheter et garder »", f"{s['perf']:+.1f} % / {s['perf_bh']:+.1f} %"),
        (s["perf"] > 0, "En gain, frais compris", f"{s['perf']:+.1f} %"),
        (s["dd"] < REEL_CHUTE_MAX, f"Chute max sous {REEL_CHUTE_MAX} %", f"{s['dd']:.1f} %"),
    ]
    if sb is not None:
        ok = sb["gain_moy"] > 0 and s["nb"] > 0 and s["gain_moy"] >= sb["gain_moy"] / 2
        c.append((ok, "Direct cohérent avec le test historique",
                  f"{s['gain_moy']:+.2f} % / {sb['gain_moy']:+.2f} % par pari"))
    return c


def verdict(s):
    conditions = [(ok, f"{txt} ({val})") for ok, txt, val in conditions_reel(s)]
    lignes = [f"- {'✅' if ok else '⬜'} {txt}" for ok, txt in conditions]
    tout = all(ok for ok, _ in conditions)
    conclusion = ("**Toutes les conditions sont remplies : on peut discuter d'un petit essai en réel.**"
                  if tout else "**Pas encore d'argent réel** : toutes les cases doivent être cochées.")
    return "\n".join(lignes) + "\n\n" + conclusion + "\n"


def ecrire_rapport(etat, donnees, etat_aud=None):
    s = stats(etat)
    maj = datetime.now(FUSEAU).strftime("%d/%m/%Y à %Hh%M")
    pos = []
    for a, p in etat["positions"].items():
        prix = dernier_prix(donnees, a, p)
        lat = latent(p, prix)
        pos.append(f"| {a} | {STRATEGIES[p['strategie']]} | {date(p['t'])} | {p['entree']:.4g} | {prix:.4g} | {p['stop']:.4g} | "
                   f"{p['objectif']:.4g} | {f"{100 * p['p']:.0f} %" if p.get('p') is not None else '–'} | {lat:+.2f} € |")
    bloc_pos = ("| Actif | Stratégie | Ouvert | Entrée | Prix actuel | Stop | Objectif | Proba. estimée | Latent |\n"
                "|---|---|---|---|---|---|---|---|---|\n" + "\n".join(pos)) if pos else "_Aucune position ouverte._"
    dec = []
    for x in reversed(etat["decisions"][-8:]):
        p = f"{100 * x['p']:.0f} %" if "p" in x else "–"
        e = f"{100 * x['esperance']:+.2f} %" if "esperance" in x else "–"
        mise = f"{x['mise']:.0f} € engagés" if "mise" in x else "pas de mise"
        dec.append(f"| {date(x['t'])} | {x['actif']} | {STRATEGIES.get(x.get('strategie'), '–')} | {x['n']} | {p} | {e} | {x['raison']} — {mise} |")
    bloc_dec = ("| Quand | Actif | Stratégie | Signaux passés | Proba. gain | Espérance | Décision |\n"
                "|---|---|---|---|---|---|---|\n" + "\n".join(dec)) if dec else "_Aucun signal depuis le démarrage._"
    strat = "\n".join(f"| {v['nom']} | {v['nb']} | {v['reussite']:.0f} % | {v['gains']:+.2f} € |"
                      for v in stats_strategies(etat["trades"]).values())

    investi = sum(p["cout"] for p in etat["positions"].values())
    latent_total = sum(latent(p, dernier_prix(donnees, a, p)) for a, p in etat["positions"].items())
    gains_realises = sum(x["resultat"] for x in etat["trades"])
    valeur = etat["liquidites"] + investi + latent_total
    mult, risque, pos_max = niveau_mise(valeur)
    fng = indice_peur(etat["dernier_t"])

    with open(F_RAPPORT, "w", encoding="utf-8") as f:
        f.write(f"""# 🤖 Bot de trading virtuel

**Mis à jour le {maj}** (heure de Saint-Barth) · {len(donnees)} actifs ({TYPE_ACTIFS}) en euros · bougies de 4 h · **aucun argent réel**

## 🧠 Analyse du bot

{analyse_auto(donnees, etat, etat_aud)}

## 🔥 Portefeuille Audacieux (parie sur tous les signaux)

{f"Valeur : **{stats(etat_aud)['valeur']:.2f} €** ({stats(etat_aud)['perf']:+.2f} %) · {stats(etat_aud)['nb']} paris terminés · {len(etat_aud['positions'])} en cours" if etat_aud else "–"}

## 👛 Portefeuille Prudent

| | |
|---|---|
| Capital de départ | {CAPITAL_INITIAL:.2f} € |
| Disponible | {etat['liquidites']:.2f} € |
| Engagé dans des paris en cours | {investi:.2f} € |
| **Valeur totale** | **{valeur:.2f} € ({100 * (valeur / CAPITAL_INITIAL - 1):+.2f} %)** |

## 💰 Gains accumulés

| | |
|---|---|
| Gains encaissés (paris terminés) | **{gains_realises:+.2f} €** |
| Gains en cours (paris ouverts) | {latent_total:+.2f} € |
| Niveau de mise actuel | x{mult:.2f} → jusqu'à {100 * risque:.2f} % de risque et {100 * pos_max:.0f} % du portefeuille par pari |
| Humeur du marché | {fng if fng is not None else '–'}/100 ({libelle_peur(fng)}) → mises x{multiplicateur_peur(fng):.2f} |

## 📈 Comparaison

| | Bot | Acheter et garder |
|---|---|---|
| Valeur | **{s['valeur']:.2f} €** | {s['bh']:.2f} € |
| Performance | **{s['perf']:+.2f} %** | {s['perf_bh']:+.2f} % |

{s['nb']} trades terminés · réussite {s['reussite']:.0f} % · gain moyen {s['gain_moy']:+.2f} % par trade · chute max {s['dd']:.1f} %

![Courbe](courbe.svg)

## 🧩 Par stratégie

| Stratégie | Paris terminés | Réussite | Gains |
|---|---|---|---|
{strat}

## Feu vert pour l'argent réel ?

{verdict(s)}
## Positions ouvertes

{bloc_pos}

## Dernières décisions

{bloc_dec}

## Derniers trades

{tableau_trades(etat['trades'])}
---
Test historique sur ~4 mois : voir [backtest.md](backtest.md) · Journal complet : [journal.csv](journal.csv)
""")
    with open(F_COURBE, "w", encoding="utf-8") as f:
        f.write(svg_courbe(etat["courbe"], "Capital virtuel"))
    with open(F_JOURNAL, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["actif", "strategie", "ouverture", "fermeture", "prix_entree", "prix_sortie",
                    "mise", "resultat", "resultat_pct", "raison"])
        for x in etat["trades"]:
            w.writerow([x["actif"], x.get("strategie", ""), date(x["ouverture"]), date(x["fermeture"]), x["prix_entree"],
                        x["prix_sortie"], x["mise"], x["resultat"], x["resultat_pct"], x["raison"]])


def ecrire_backtest(donnees, issues):
    """Rejoue la stratégie sur tout l'historique disponible (~4 mois)."""
    t_debut = max(d["b"][CHAUFFE]["t"] for d in donnees.values())
    bt = avancer(etat_neuf(t_debut, donnees), donnees, issues)
    s = stats(bt)
    # Contrôle anti sur-ajustement : le même test rejoué en deux moitiés séparées.
    # Si une moitié s'effondre, les réglages tiennent peut-être surtout sur l'autre.
    temps = sorted({b["t"] for d in donnees.values() for b in d["b"] if b["t"] >= t_debut})
    t_milieu = temps[len(temps) // 2]
    moitie1 = stats(avancer(etat_neuf(t_debut, donnees), donnees, issues, t_fin=t_milieu))
    moitie2 = stats(avancer(etat_neuf(t_milieu, donnees), donnees, issues))
    # Résultats par sens : d'où vient le gain, paris à la hausse ou à la baisse ?
    sens = {}
    for nom, test in (("Paris à la hausse", lambda x: x.get("strategie") not in BAISSE),
                      ("Paris à la baisse", lambda x: x.get("strategie") in BAISSE)):
        tr = [x for x in bt["trades"] if test(x)]
        sens[nom] = (len(tr), 100 * sum(x["resultat"] > 0 for x in tr) / len(tr) if tr else 0,
                     sum(x["resultat"] for x in tr))
    with open(F_BACKTEST, "w", encoding="utf-8") as f:
        f.write(f"""# 🔁 Test historique (backtest)

Rejoue la même stratégie sur les {s['jours']:.0f} derniers jours de prix, comme si le bot avait tourné.
Les probabilités sont estimées uniquement avec le passé de chaque décision.

| | Bot | Acheter et garder | Mixte ({100 * PART_GARDEE:.0f} % gardé) |
|---|---|---|---|
| Performance | **{s['perf']:+.2f} %** | {s['perf_bh']:+.2f} % | {s['perf_mixte']:+.2f} % |
| Valeur finale | {s['valeur']:.2f} € | {s['bh']:.2f} € | {CAPITAL_INITIAL * (1 + s['perf_mixte'] / 100):.2f} € |

{s['nb']} trades · réussite {s['reussite']:.0f} % · gain moyen {s['gain_moy']:+.2f} % par trade · chute max {s['dd']:.1f} %
Signaux repérés au total (avant filtre de probabilité) : {len(issues)}

| Stratégie | Paris | Réussite | Gains |
|---|---|---|---|
""" + "\n".join(f"| {v['nom']} | {v['nb']} | {v['reussite']:.0f} % | {v['gains']:+.2f} € |"
                for v in stats_strategies(bt["trades"]).values()) + f"""

![Courbe](courbe_backtest.svg)

## Contrôle en deux moitiés (anti sur-ajustement)

| Période | Performance | Acheter et garder | Trades | Réussite | Chute max |
|---|---|---|---|---|---|
| Première moitié | {moitie1['perf']:+.2f} % | {moitie1['perf_bh']:+.2f} % | {moitie1['nb']} | {moitie1['reussite']:.0f} % | {moitie1['dd']:.1f} % |
| Deuxième moitié | {moitie2['perf']:+.2f} % | {moitie2['perf_bh']:+.2f} % | {moitie2['nb']} | {moitie2['reussite']:.0f} % | {moitie2['dd']:.1f} % |

## Par sens de pari

| Sens | Paris | Réussite | Gains |
|---|---|---|---|
""" + "\n".join(f"| {nom} | {nb} | {reussite:.0f} % | {gains:+.2f} € |"
                for nom, (nb, reussite, gains) in sens.items()) + f"""

⚠️ Un bon test historique ne garantit rien : seul le test en direct sur plusieurs mois compte.

## Trades simulés

{tableau_trades(bt['trades'], 40)}""")
    with open(F_COURBE_BT, "w", encoding="utf-8") as f:
        f.write(svg_courbe(bt["courbe"], "Test historique"))
    return s


# ----------------------------------------------------------------------------
# PROGRAMME PRINCIPAL
# ----------------------------------------------------------------------------
def charger_etat_audacieux(donnees):
    if os.path.exists(F_ETAT_AUDACIEUX):
        with open(F_ETAT_AUDACIEUX, encoding="utf-8") as f:
            return json.load(f)
    t0 = min(d["b"][-1]["t"] for d in donnees.values())
    print("Premier lancement du portefeuille Audacieux :", CAPITAL_INITIAL, "€")
    return etat_neuf(t0, donnees)


def main(source=None):
    donnees = charger_donnees(source)
    issues = issues_signaux(donnees)

    etat = None
    if os.path.exists(F_ETAT):
        with open(F_ETAT, encoding="utf-8") as f:
            etat = json.load(f)
        if etat.get("version") != ETAT_VERSION:
            print("Nouvelle version du bot : nouveau départ à", CAPITAL_INITIAL, "€")
            etat = None
    if etat is None:
        t0 = min(d["b"][-1]["t"] for d in donnees.values())
        etat = etat_neuf(t0, donnees)
        print("Premier lancement : capital virtuel de", CAPITAL_INITIAL, "€")

    etat = avancer(etat, donnees, issues)
    with open(F_ETAT, "w", encoding="utf-8") as f:
        json.dump(etat, f)

    # Portefeuille Audacieux (démarre à 1 000 €, en même temps que le Prudent s'il redémarre)
    etat_aud = charger_etat_audacieux(donnees)
    if etat_aud.get("debut_t") != etat["debut_t"] and len(etat["courbe"]) <= 1:
        etat_aud = etat_neuf(etat["debut_t"], donnees)   # départ commun pour une comparaison juste
    etat_aud = avancer(etat_aud, donnees, issues, audacieux=True)
    with open(F_ETAT_AUDACIEUX, "w", encoding="utf-8") as f:
        json.dump(etat_aud, f)

    ecrire_rapport(etat, donnees, etat_aud)
    s = ecrire_backtest(donnees, issues)
    print(f"Direct : {valeur_totale(etat, donnees, etat['dernier_t']):.2f} € | "
          f"positions : {list(etat['positions'])} | trades : {len(etat['trades'])}")
    print(f"Backtest : {s['perf']:+.2f} % contre {s['perf_bh']:+.2f} % (acheter et garder), {s['nb']} trades")


if __name__ == "__main__":
    main()
