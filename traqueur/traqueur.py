"""
Traqueur des meilleurs traders Hyperliquid (VIRTUEL, aucun ordre réel).

Sur Hyperliquid, tout est public : classement des traders et positions de chaque portefeuille.
Toutes les 4 h, ce script :
  1. choisit les traders RÉGULIERS (gagnants sur le mois ET depuis le début, gros compte,
     pas des robots de « market making » qui font un volume énorme) ;
  2. relève leurs positions ouvertes (crypto, hausse/baisse, levier) ;
  3. calcule leur « consensus » sur nos cryptos (ex. 80 % de l'argent à la hausse sur le BTC) ;
  4. fait tourner un portefeuille virtuel « Suiveur » de 1 000 € qui suit ce consensus,
     sans levier, avec les frais Kraken, pour voir si les copier rapporterait vraiment.
Page publiée dans site/traqueur/.
"""

import html
import json
import os
import sys
import time
import urllib.request
from datetime import datetime

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import bot  # noqa: E402  (pour les frais, le fuseau horaire et la liste des cryptos)

# ----------------------------------------------------------------------------
# RÉGLAGES
# ----------------------------------------------------------------------------
NB_TRADERS = 25                # nombre de traders suivis
COMPTE_MIN = 50_000            # taille minimale du compte ($)
ROI_MOIS_MIN = 0.05            # au moins +5 % sur le mois
ROI_TOTAL_MIN = 0.20           # au moins +20 % depuis le début
ROTATION_MAX = 100             # volume du mois / compte : au-delà, c'est un robot de market making
COINS = list(bot.PAIRES.keys())  # nos cryptos (BTC, ETH, SOL…) ; l'or n'est pas sur Hyperliquid
COINS = [c for c in COINS if c not in ("OR", "PAXG")]
MIN_TRADERS_SIGNAL = 3         # au moins 3 traders positionnés sur la crypto
ACCORD_MIN = 0.70              # au moins 70 % de l'argent dans le même sens
PART_PAR_POSITION = 0.20       # le Suiveur met 20 % du portefeuille par position (5 max, sans levier)
FRAIS = bot.FRAIS + bot.GLISSEMENT
CAPITAL = 1000.0

DOSSIER = os.path.dirname(os.path.abspath(__file__))
F_ETAT = os.path.join(DOSSIER, "etat.json")
SITE = os.path.join(RACINE, "site", "traqueur")
URL_CLASSEMENT = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"
URL_INFO = "https://api.hyperliquid.xyz/info"


def requete(url, corps=None):
    data = json.dumps(corps).encode() if corps is not None else None
    req = urllib.request.Request(url, data=data, headers={
        "User-Agent": "bot-trading-virtuel", "Content-Type": "application/json"})
    for essai in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            if essai == 2:
                raise
            time.sleep(3)


def perf(row, fenetre):
    for nom, v in row.get("windowPerformances", []):
        if nom == fenetre:
            return float(v.get("pnl") or 0), float(v.get("roi") or 0), float(v.get("vlm") or 0)
    return 0.0, 0.0, 0.0


def choisir_traders():
    rows = requete(URL_CLASSEMENT)["leaderboardRows"]
    retenus = []
    for r in rows:
        compte = float(r.get("accountValue") or 0)
        pnl_m, roi_m, vlm_m = perf(r, "month")
        pnl_t, roi_t, _ = perf(r, "allTime")
        if (compte >= COMPTE_MIN and pnl_m > 0 and roi_m >= ROI_MOIS_MIN
                and pnl_t > 0 and roi_t >= ROI_TOTAL_MIN and vlm_m > 0
                and vlm_m / compte <= ROTATION_MAX):
            retenus.append({"adresse": r["ethAddress"], "nom": r.get("displayName") or "",
                            "compte": compte, "pnl_mois": pnl_m, "roi_mois": roi_m,
                            "pnl_total": pnl_t, "roi_total": roi_t})
    # les plus gros gains du mois parmi les traders réguliers
    retenus.sort(key=lambda t: -t["pnl_mois"])
    return retenus[:NB_TRADERS], len(rows)


def relever_positions(traders):
    for t in traders:
        t["positions"] = []
        try:
            etat = requete(URL_INFO, {"type": "clearinghouseState", "user": t["adresse"]})
        except Exception as e:
            print(f"⚠️ {t['adresse'][:10]} : {e}")
            continue
        for ap in etat.get("assetPositions", []):
            p = ap["position"]
            taille = float(p["szi"])
            if taille == 0:
                continue
            t["positions"].append({"coin": p["coin"], "sens": 1 if taille > 0 else -1,
                                   "valeur": float(p.get("positionValue") or 0),
                                   "levier": float((p.get("leverage") or {}).get("value") or 1),
                                   "entree": float(p.get("entryPx") or 0),
                                   "latent": float(p.get("unrealizedPnl") or 0)})
        time.sleep(0.3)


def consensus(traders):
    out = {}
    for c in COINS:
        hausse = baisse = 0.0
        n_h = n_b = 0
        for t in traders:
            for p in t["positions"]:
                if p["coin"] == c:
                    if p["sens"] > 0:
                        hausse += p["valeur"]; n_h += 1
                    else:
                        baisse += p["valeur"]; n_b += 1
        total = hausse + baisse
        part = hausse / total if total else 0.5
        signal = 0
        if n_h + n_b >= MIN_TRADERS_SIGNAL:
            if part >= ACCORD_MIN:
                signal = 1
            elif part <= 1 - ACCORD_MIN:
                signal = -1
        out[c] = {"hausse": hausse, "baisse": baisse, "n_h": n_h, "n_b": n_b,
                  "part_hausse": part, "signal": signal}
    return out


def charger_etat(prix):
    if os.path.exists(F_ETAT):
        with open(F_ETAT, encoding="utf-8") as f:
            return json.load(f)
    return {"debut": int(time.time()), "liquidites": CAPITAL, "positions": {}, "trades": [],
            "courbe": [], "btc_depart": prix.get("BTC"), "historique": [], "decisions": []}


def valeur_position(p, px):
    return p["montant"] * (1 + p["sens"] * (px / p["prix"] - 1))


def suiveur(etat, cons, prix, maintenant):
    """Le portefeuille virtuel suit le consensus : ferme ce qui n'est plus soutenu, ouvre le nouveau."""
    decisions = []
    for c, p in list(etat["positions"].items()):
        if cons.get(c, {}).get("signal", 0) != p["sens"] and c in prix:
            brut = valeur_position(p, prix[c])
            net = brut * (1 - FRAIS)
            res = net - p["montant"]
            etat["liquidites"] += net
            etat["trades"].append({"coin": c, "sens": p["sens"], "entree": p["prix"], "sortie": prix[c],
                                   "ouvert": p["t"], "ferme": maintenant, "resultat": round(res, 2),
                                   "pct": round(100 * res / p["montant"], 2)})
            del etat["positions"][c]
            decisions.append(f"Fermé {c} ({'hausse' if p['sens'] > 0 else 'baisse'}) : {res:+.2f} € — les traders ne sont plus d'accord")
    valeur = etat["liquidites"] + sum(valeur_position(p, prix.get(c, p["prix"])) for c, p in etat["positions"].items())
    candidats = sorted((c for c, v in cons.items() if v["signal"] and c not in etat["positions"] and c in prix),
                       key=lambda c: -abs(cons[c]["part_hausse"] - 0.5))
    for c in candidats:
        mise = min(valeur * PART_PAR_POSITION, etat["liquidites"])
        if mise < 10:
            break
        etat["liquidites"] -= mise
        sens = cons[c]["signal"]
        etat["positions"][c] = {"sens": sens, "prix": prix[c], "montant": mise * (1 - FRAIS), "t": maintenant}
        accord = cons[c]["part_hausse"] if sens > 0 else 1 - cons[c]["part_hausse"]
        decisions.append(f"Ouvert {c} à la {'hausse' if sens > 0 else 'baisse'} ({mise:.0f} €) — {100 * accord:.0f} % de l'argent des traders dans ce sens")
    return decisions


# ----------------------------------------------------------------------------
# PAGE
# ----------------------------------------------------------------------------
def prix_txt(x):
    s = f"{x:,.0f}" if x >= 100 else f"{x:,.2f}" if x >= 1 else f"{x:.4f}"
    return s.replace(",", " ").replace(".", ",")


def millions(x):
    return (f"{x / 1e6:.1f} M$" if x >= 1e6 else f"{x / 1e3:.0f} k$").replace(".", ",")


def page(etat, traders, cons, prix, nb_classement):
    from dashboard import euros, pct, couleur
    valeur = etat["liquidites"] + sum(valeur_position(p, prix.get(c, p["prix"])) for c, p in etat["positions"].items())
    perf_s = 100 * (valeur / CAPITAL - 1)
    btc0 = etat.get("btc_depart") or prix.get("BTC")
    perf_bh = 100 * (prix["BTC"] / btc0 - 1) if btc0 and prix.get("BTC") else 0
    jours = (time.time() - etat["debut"]) / 86400
    nb = len(etat["trades"])
    gagnes = sum(1 for t in etat["trades"] if t["resultat"] > 0)

    lignes_cons = ""
    for c in sorted(cons, key=lambda c: -(cons[c]["hausse"] + cons[c]["baisse"])):
        v = cons[c]
        n = v["n_h"] + v["n_b"]
        if not n:
            lignes_cons += f'<div class="ligne"><div><b>{c}</b><br><small>aucun trader positionné</small></div><div class="droite"><small>–</small></div></div>'
            continue
        etiquette = ('<span class="badge ok">suivre ↑</span>' if v["signal"] > 0 else
                     '<span class="badge" style="color:var(--rouge)">suivre ↓</span>' if v["signal"] < 0 else
                     '<span class="badge">pas d\'accord</span>')
        lignes_cons += (f'<div class="ligne"><div><b>{c}</b> {etiquette}<br><small>{v["n_h"]} à la hausse · {v["n_b"]} à la baisse · '
                        f'{millions(v["hausse"] + v["baisse"])} engagés</small>'
                        f'<div class="jauge" style="background:linear-gradient(90deg,var(--vert) {100 * v["part_hausse"]:.0f}%,var(--rouge) {100 * v["part_hausse"]:.0f}%)"></div></div>'
                        f'<div class="droite"><b class="{"pos" if v["part_hausse"] >= .5 else "neg"}">{100 * v["part_hausse"]:.0f} %</b><br><small>à la hausse</small></div></div>')

    lignes_tr = ""
    for t in traders:
        nom = html.escape(t["nom"]) or f'{t["adresse"][:6]}…{t["adresse"][-4:]}'
        pos = ", ".join(f'{p["coin"]}{"↑" if p["sens"] > 0 else "↓"}' for p in sorted(t["positions"], key=lambda p: -p["valeur"])[:5]) or "aucune position"
        lev = [p["levier"] for p in t["positions"]]
        lev_txt = f' · levier moyen x{sum(lev) / len(lev):.0f}' if lev else ""
        lignes_tr += (f'<div class="ligne"><div><a href="https://hypurrscan.io/address/{t["adresse"]}" style="color:var(--texte)"><b>{nom}</b></a><br>'
                      f'<small>{html.escape(pos)}{lev_txt}</small></div>'
                      f'<div class="droite"><b class="pos">{pct(100 * t["roi_mois"])}</b><br><small>mois · {pct(100 * t["roi_total"])} total</small><br>'
                      f'<small>compte {millions(t["compte"])}</small></div></div>')

    lignes_pos = "".join(
        f'<div class="ligne"><div><b>{c}</b> {"↑ hausse" if p["sens"] > 0 else "↓ baisse"}<br><small>entrée {prix_txt(p["prix"])} $ · {euros(p["montant"])}</small></div>'
        f'<div class="droite {couleur(valeur_position(p, prix.get(c, p["prix"])) - p["montant"])}">{euros(valeur_position(p, prix.get(c, p["prix"])) - p["montant"], True)}</div></div>'
        for c, p in etat["positions"].items()) or '<p class="vide">Aucune position : les traders ne sont d\'accord sur rien pour l\'instant.</p>'
    lignes_trades = "".join(
        f'<div class="ligne"><div><b>{t["coin"]}</b> {"↑" if t["sens"] > 0 else "↓"}<br><small>{datetime.fromtimestamp(t["ferme"], bot.FUSEAU).strftime("%d/%m %Hh")}</small></div>'
        f'<div class="droite {couleur(t["resultat"])}">{euros(t["resultat"], True)}<br><small>{pct(t["pct"])}</small></div></div>'
        for t in reversed(etat["trades"][-15:])) or '<p class="vide">Pas encore de position fermée.</p>'
    lignes_dec = "".join(f'<div class="ligne"><div><small>{html.escape(d)}</small></div></div>' for d in reversed(etat["decisions"][-12:])) \
        or '<p class="vide">Pas encore de décision.</p>'

    maj = datetime.now(bot.FUSEAU).strftime("%d/%m/%Y à %Hh%M")
    with open(os.path.join(RACINE, "dashboard.py"), encoding="utf-8") as f:
        src = f.read()
    css = src[src.index("<style>"):src.index("</style>") + 8].replace("{{", "{").replace("}}", "}")
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="../icone-192.png"><title>Traqueur</title>{css}</head><body>
<h1>🕵️ Traqueur des meilleurs traders</h1>
<div class="sous">Hyperliquid · mis à jour le {maj} · <a href="../" style="color:var(--accent)">← bot crypto</a></div>

<h2>🧭 Portefeuille Suiveur (virtuel)</h2>
<div class="carte hero"><div class="etiq">Valeur totale</div><div class="valeur">{euros(valeur)}</div>
<div class="{couleur(perf_s)}"><b>{pct(perf_s)}</b> <small>en {jours:.0f} jour(s) · {nb} positions fermées · réussite {100 * gagnes / nb if nb else 0:.0f} %</small></div></div>
<div class="grille"><div class="carte"><div class="etiq">Suiveur</div><div class="chiffre {couleur(perf_s)}">{pct(perf_s)}</div></div>
<div class="carte"><div class="etiq">Garder du BTC</div><div class="chiffre {couleur(perf_bh)}">{pct(perf_bh)}</div><small>même période</small></div></div>
<small>Le Suiveur prend une position (sans levier, {100 * PART_PAR_POSITION:.0f} % du portefeuille) quand au moins {MIN_TRADERS_SIGNAL} traders sont positionnés sur une crypto
et que {100 * ACCORD_MIN:.0f} % de leur argent va dans le même sens. Il la ferme quand ils ne sont plus d'accord. Frais Kraken compris.</small>

<h2>🎯 Positions du Suiveur</h2><div class="carte liste">{lignes_pos}</div>

<h2>📊 Consensus des traders sur nos cryptos</h2><div class="carte liste">{lignes_cons}</div>

<h2>🏆 Traders suivis ({len(traders)})</h2>
<div class="carte liste">{lignes_tr or '<p class="vide">Aucun trader ne passe les filtres.</p>'}</div>
<small>Choisis parmi {nb_classement} traders du classement : compte d'au moins {COMPTE_MIN // 1000} k$, en gain sur le mois (+{100 * ROI_MOIS_MIN:.0f} % mini)
ET depuis le début (+{100 * ROI_TOTAL_MIN:.0f} % mini), robots de market making exclus. Classés par gain du mois. Appuie sur un nom pour voir tout son historique.</small>

<h2>🧠 Dernières décisions</h2><div class="carte liste">{lignes_dec}</div>
<h2>🧾 Positions fermées</h2><div class="carte liste">{lignes_trades}</div>
<small>⚠️ Rien ne garantit qu'un trader gagnant continue de gagner, et on les voit avec jusqu'à 4 h de retard. C'est justement ce que le Suiveur teste, en virtuel.</small>
</body></html>"""


def main():
    maintenant = int(time.time())
    traders, nb_classement = choisir_traders()
    relever_positions(traders)
    mids = requete(URL_INFO, {"type": "allMids"})
    prix = {c: float(mids[c]) for c in COINS if c in mids}
    cons = consensus(traders)
    etat = charger_etat(prix)
    decisions = suiveur(etat, cons, prix, maintenant)
    heure = datetime.fromtimestamp(maintenant, bot.FUSEAU).strftime("%d/%m %Hh")
    etat["decisions"] = (etat["decisions"] + [f"{heure} · {d}" for d in decisions])[-50:]
    valeur = etat["liquidites"] + sum(valeur_position(p, prix.get(c, p["prix"])) for c, p in etat["positions"].items())
    etat["courbe"] = (etat["courbe"] + [[maintenant, round(valeur, 2), prix.get("BTC")]])[-2000:]
    # historique compact du consensus, pour étudier plus tard si les traders avaient vu juste
    etat["historique"] = (etat["historique"] + [{"t": maintenant, "prix": prix,
                          "cons": {c: [round(v["part_hausse"], 3), v["n_h"] + v["n_b"]] for c, v in cons.items()}}])[-1000:]
    etat["traders"] = [{k: t[k] for k in ("adresse", "nom", "roi_mois", "roi_total", "compte")} for t in traders]
    with open(F_ETAT, "w", encoding="utf-8") as f:
        json.dump(etat, f, ensure_ascii=False, indent=1)
    os.makedirs(SITE, exist_ok=True)
    with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(etat, traders, cons, prix, nb_classement))
    print(f"Traqueur : {len(traders)} traders suivis sur {nb_classement} · Suiveur {valeur:.2f} € · "
          f"{len(etat['positions'])} position(s)")
    for d in decisions:
        print("  " + d)


if __name__ == "__main__":
    main()
