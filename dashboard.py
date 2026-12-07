"""
Tableau de bord du bot de trading virtuel.
Lit etat.json (écrit par bot.py), récupère les prix actuels et génère site/index.html,
publié ensuite par GitHub Pages.
"""

import html
import json
import os
from datetime import datetime

import bot

SITE = os.path.join(bot.DOSSIER, "site")


def euros(v, signe=False):
    s = f"{v:+,.2f}" if signe else f"{v:,.2f}"
    return s.replace(",", " ").replace(".", ",") + " €"


def pct(v, signe=True):
    return (f"{v:+.2f}" if signe else f"{v:.2f}").replace(".", ",") + " %"


def couleur(v):
    return "pos" if v > 0 else "neg" if v < 0 else ""


def graphique(courbe, id_):
    if len(courbe) < 2:
        return '<p class="vide">La courbe apparaîtra après quelques mises à jour (toutes les 4 h).</p>'
    L, H, mg = 600, 240, 8
    vals = [v for _, a, b in courbe for v in (a, b)] + [bot.CAPITAL_INITIAL]
    lo, hi = min(vals), max(vals)
    marge = (hi - lo) * 0.08 or 1
    lo, hi = lo - marge, hi + marge
    t0, t1 = courbe[0][0], courbe[-1][0]
    X = lambda t: mg + (L - 2 * mg) * (t - t0) / max(t1 - t0, 1)
    Y = lambda v: H - mg - (H - 2 * mg) * (v - lo) / (hi - lo)
    ligne = lambda k: " ".join(f"{X(r[0]):.1f},{Y(r[k]):.1f}" for r in courbe)
    aire = f"{X(t0):.1f},{H} " + ligne(1) + f" {X(t1):.1f},{H}"
    y0 = Y(bot.CAPITAL_INITIAL)
    return f"""<svg viewBox="0 0 {L} {H}" preserveAspectRatio="none" class="graph" role="img" aria-label="Évolution du portefeuille">
<defs><linearGradient id="g{id_}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="var(--accent)" stop-opacity=".35"/><stop offset="1" stop-color="var(--accent)" stop-opacity="0"/></linearGradient></defs>
<line x1="0" x2="{L}" y1="{y0:.1f}" y2="{y0:.1f}" class="ref"/>
<polygon points="{aire}" fill="url(#g{id_})"/>
<polyline points="{ligne(2)}" class="bh"/>
<polyline points="{ligne(1)}" class="bot"/>
</svg>
<div class="axe"><span>{bot.date(t0)}</span><span>{euros(hi)} max · {euros(lo)} min</span><span>{bot.date(t1)}</span></div>
<div class="legende"><span><i class="l-bot"></i>Bot</span><span><i class="l-bh"></i>Acheter et garder</span><span><i class="l-ref"></i>Départ {euros(bot.CAPITAL_INITIAL)}</span></div>"""


def lignes_trades(trades, n):
    if not trades:
        return '<p class="vide">Aucun pari terminé pour l\'instant.</p>'
    out = []
    for x in reversed(trades[-n:]):
        out.append(f"""<div class="ligne">
<div><b>{x['actif']}</b> <span class="tag">{bot.STRATEGIES.get(x.get('strategie'), '')}</span> <small>{bot.date(x['ouverture'])} → {bot.date(x['fermeture'])}</small><br><small>{html.escape(x['raison'])} · mise {euros(x['mise'])}</small></div>
<div class="droite {couleur(x['resultat'])}"><b>{euros(x['resultat'], True)}</b><br><small>{pct(x['resultat_pct'])}</small></div></div>""")
    return "".join(out)


def blocs_strat(trades):
    out = []
    for v in bot.stats_strategies(trades).values():
        out.append(f"""<div class="carte"><div class="etiq">{v['nom']}</div>
<div class="chiffre {couleur(v['gains'])}">{euros(v['gains'], True)}</div>
<small>{v['nb']} paris · réussite {v['reussite']:.0f} %</small></div>""")
    return '<div class="grille3" style="margin-bottom:10px">' + "".join(out) + "</div>"


def bloc_positions(etat, donnees):
    pos_html = []
    for a, p in etat["positions"].items():
        prix = bot.dernier_prix(donnees, a, p)
        lat = bot.latent(p, prix)
        prog = (prix - p["stop"]) / (p["objectif"] - p["stop"] or 1e-9)   # 0 = stop, 1 = objectif
        prog = max(0, min(1, prog))
        proba = f" · proba. {100 * p['p']:.0f} %" if p.get("p") is not None else ""
        pos_html.append(f"""<div class="carte pos-carte">
<div class="ligne"><div><b>{a}</b> <span class="tag">{bot.STRATEGIES[p['strategie']]}</span> <small>{'pari à la baisse · ' if bot.est_baisse(p) else ''}depuis {bot.date(p['t'])}</small><br><small>mise {euros(p['cout'])}{proba}</small></div>
<div class="droite {couleur(lat)}"><b>{euros(lat, True)}</b></div></div>
<div class="jauge"><div style="width:{100 * prog:.0f}%"></div></div>
<div class="axe"><span>stop {prix_fmt(p['stop'])}</span><span>actuel {prix_fmt(prix)}</span><span>objectif {prix_fmt(p['objectif'])}</span></div></div>""")
    return "".join(pos_html) or '<p class="vide">Aucun pari en cours.</p>'


def bloc_decisions(etat, n=8):
    dec = []
    for x in reversed(etat["decisions"][-n:]):
        engage = "mise" in x
        detail = (f"proba. {100 * x['p']:.0f} % · espérance {pct(100 * x['esperance'])}"
                  if "p" in x else f"{x['n']} signaux passés")
        if x.get("peur") is not None:
            detail += f" · humeur {x['peur']}"
        dec.append(f"""<div class="ligne"><div><b>{x['actif']}</b> <span class="tag">{bot.STRATEGIES.get(x.get('strategie'), '')}</span> <small>{bot.date(x['t'])}</small><br><small>{detail}</small></div>
<div class="droite"><span class="badge {'ok' if engage else ''}">{euros(x['mise']) + ' misés' if engage else html.escape(x['raison'])}</span></div></div>""")
    return "".join(dec) or '<p class="vide">Aucun signal analysé pour l\'instant.</p>'


def bloc_radar(donnees):
    lignes = []
    for x in bot.radar(donnees):
        coul = "pos" if x["tendance"] == "hausse" else "neg" if x["tendance"] == "baisse" else ""
        fleche = "↗" if x["tendance"] == "hausse" else "↘" if x["tendance"] == "baisse" else "→"
        lignes.append(f"""<div class="ligne"><div><b>{x['actif']}</b> <small class="{couleur(x['var24h'])}">{pct(x['var24h'])} 24 h</small><br><small>{html.escape(x['piste'])}</small></div>
<div class="droite"><span class="{coul}">{fleche} {x['tendance']}</span><br><small>RSI {x['rsi']:.0f}</small>
<div class="proche"><div style="width:{x['proche']}%"></div></div></div></div>""")
    return "".join(lignes)


def generer():
    donnees = bot.charger_donnees()
    issues = bot.issues_signaux(donnees)
    with open(bot.F_ETAT, encoding="utf-8") as f:
        etat = json.load(f)
    etat_aud = None
    if os.path.exists(bot.F_ETAT_AUDACIEUX):
        with open(bot.F_ETAT_AUDACIEUX, encoding="utf-8") as f:
            etat_aud = json.load(f)
    sa = bot.stats(etat_aud) if etat_aud else None
    analyse = bot.analyse_auto(donnees, etat, etat_aud)

    s = bot.stats(etat)
    investi = sum(p["cout"] for p in etat["positions"].values())
    latent = sum(bot.latent(p, bot.dernier_prix(donnees, a, p)) for a, p in etat["positions"].items())
    encaisse = sum(x["resultat"] for x in etat["trades"])
    valeur = etat["liquidites"] + investi + latent
    perf = 100 * (valeur / bot.CAPITAL_INITIAL - 1)
    mult, risque, pos_max = bot.niveau_mise(valeur)
    fng = bot.indice_peur(etat["dernier_t"])
    mp = bot.multiplicateur_peur(fng)
    effet = ("mises augmentées (x1,25)" if mp > 1 else "mises réduites (x0,75)" if mp < 1
             else "mises normales")
    pos_curseur = fng if fng is not None else 50

    positions = bloc_positions(etat, donnees)
    decisions = bloc_decisions(etat)
    # Backtest
    t_debut = max(d["b"][bot.CHAUFFE]["t"] for d in donnees.values())
    bt = bot.avancer(bot.etat_neuf(t_debut, donnees), donnees, issues)
    sb = bot.stats(bt)
    bt_aud = bot.avancer(bot.etat_neuf(t_debut, donnees), donnees, issues, audacieux=True)
    sba = bot.stats(bt_aud)

    # Feu vert pour l'argent réel
    conditions = bot.conditions_reel(s, sb)
    ok_total = all(c[0] for c in conditions)
    feu = "".join(f'<div class="ligne"><div>{"✅" if ok else "⬜"} {txt}</div><div class="droite"><small>{val}</small></div></div>'
                  for ok, txt, val in conditions)

    maj = datetime.now(bot.FUSEAU).strftime("%d/%m/%Y à %Hh%M")
    page = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="900">
<title>Bot Trading</title>
<meta name="theme-color" content="#0d1117">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
<style>
:root{{--bg:#0d1117;--carte:#161b22;--bord:#2a313c;--texte:#e6edf3;--doux:#8b949e;--accent:#4f9dff;--vert:#3fb950;--rouge:#f85149;--gris:#6e7681}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--texte);font:15px/1.45 system-ui,-apple-system,Roboto,sans-serif;padding:16px 16px 40px;max-width:720px;margin:auto}}
h1{{font-size:20px;margin:4px 0 2px}}h2{{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--doux);margin:26px 0 10px}}
small{{color:var(--doux);font-size:12.5px}}.sous{{color:var(--doux);font-size:13px}}
.carte{{background:var(--carte);border:1px solid var(--bord);border-radius:14px;padding:14px 16px;margin-bottom:10px}}
.hero .valeur{{font-size:38px;font-weight:700;letter-spacing:-.02em;margin:2px 0}}
.grille{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.grille .carte{{margin:0}}
.etiq{{color:var(--doux);font-size:12.5px}}.chiffre{{font-size:20px;font-weight:650;margin-top:2px}}
.pos{{color:var(--vert)}}.neg{{color:var(--rouge)}}
.ligne{{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:9px 0;border-top:1px solid var(--bord)}}
.carte>.ligne:first-child,.liste>.ligne:first-child{{border-top:0}}.droite{{text-align:right;white-space:nowrap}}
.graph{{width:100%;height:200px;display:block}}.graph .bot{{fill:none;stroke:var(--accent);stroke-width:2.5;vector-effect:non-scaling-stroke}}
.graph .bh{{fill:none;stroke:var(--gris);stroke-width:1.5;stroke-dasharray:5 4;vector-effect:non-scaling-stroke}}
.graph .ref{{stroke:var(--bord);stroke-width:1;vector-effect:non-scaling-stroke}}
.axe{{display:flex;justify-content:space-between;color:var(--doux);font-size:11.5px;margin-top:6px;gap:8px}}
.legende{{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:var(--doux);margin-top:8px}}.legende i{{display:inline-block;width:14px;height:3px;border-radius:2px;margin-right:5px;vertical-align:middle}}
.l-bot{{background:var(--accent)}}.l-bh{{background:var(--gris)}}.l-ref{{background:var(--bord)}}
.jauge{{height:6px;background:linear-gradient(90deg,var(--rouge),var(--bord) 50%,var(--vert));border-radius:4px;margin-top:10px;position:relative}}
.jauge div{{height:100%;border-right:3px solid var(--texte);border-radius:4px}}
.badge{{font-size:12px;padding:3px 9px;border-radius:999px;background:var(--bord);color:var(--doux)}}.badge.ok{{background:rgba(63,185,80,.15);color:var(--vert)}}
.niveau{{display:flex;align-items:center;gap:12px}}.niveau .barre{{flex:1;height:8px;background:var(--bord);border-radius:4px;overflow:hidden}}.niveau .barre div{{height:100%;background:var(--accent)}}
.verdict{{font-weight:600;margin-top:8px}}.vide{{color:var(--doux);font-size:14px;margin:4px 0}}

.grille3{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}.grille3 .carte{{margin:0;padding:12px 10px}}.grille3 .chiffre{{font-size:16px}}
.humeur{{height:8px;border-radius:4px;margin-top:12px;position:relative;background:linear-gradient(90deg,#f85149,#d29922 35%,#8b949e 50%,#56d364 65%,#3fb950)}}
.humeur div{{position:absolute;top:-4px;width:4px;height:16px;margin-left:-2px;border-radius:2px;background:var(--texte)}}
.analyse{{font-size:15px;line-height:1.55}}
.vs{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.vs .carte{{margin:0;padding:12px 10px;text-align:center}}.vs .chiffre{{font-size:17px}}
.proche{{width:70px;height:4px;background:var(--bord);border-radius:2px;margin:4px 0 0 auto;overflow:hidden}}.proche div{{height:100%;background:var(--accent)}}
.tag{{font-size:11px;padding:1px 7px;border-radius:999px;border:1px solid var(--bord);color:var(--doux);vertical-align:1px}}
details summary{{cursor:pointer;color:var(--accent);font-size:14px;margin-top:6px}}
</style></head><body>

<h1>📈 Bot de trading virtuel</h1>
<div class="sous">{len(donnees)} actifs ({bot.TYPE_ACTIFS}) · mis à jour le {maj} · <b>aucun argent réel</b></div>

<h2>🧠 Analyse du bot</h2>
<div class="carte analyse">{html.escape(analyse)}</div>

<h2>⚔️ Prudent contre Audacieux</h2>
<div class="vs">
<div class="carte"><div class="etiq">🛡️ Prudent</div><div class="chiffre {couleur(s['perf'])}">{pct(s['perf'])}</div><small>{s['nb']} paris</small></div>
<div class="carte"><div class="etiq">🔥 Audacieux</div><div class="chiffre {couleur(sa['perf'] if sa else 0)}">{pct(sa['perf']) if sa else '–'}</div><small>{sa['nb'] if sa else 0} paris</small></div>
<div class="carte"><div class="etiq">Acheter et garder</div><div class="chiffre {couleur(s['perf_bh'])}">{pct(s['perf_bh'])}</div><small>référence</small></div>
<div class="carte"><div class="etiq">🧺 Mixte</div><div class="chiffre {couleur(s['perf_mixte'])}">{pct(s['perf_mixte'])}</div><small>{100 * bot.PART_GARDEE:.0f} % gardé + bot</small></div>
</div>
<small>Mixte : {100 * bot.PART_GARDEE:.0f} % acheté et gardé (pour ne pas rater les remontées) et le reste confié au bot Prudent (qui gagne surtout dans les baisses). Prudent ne parie que si les probabilités sont favorables. Audacieux parie sur tous les signaux (mise fixe de {100 * bot.MISE_AUDACIEUX:.0f} %). Les chiffres trancheront.</small>

<h2>📡 Radar</h2>
<div class="carte liste">{bloc_radar(donnees)}</div>
<small>La barre bleue indique à quel point chaque actif est proche d'un signal.</small>

<h2>🛡️ Portefeuille Prudent</h2>
<div class="carte hero">
<div class="etiq">Valeur totale</div>
<div class="valeur">{euros(valeur)}</div>
<div class="{couleur(perf)}"><b>{pct(perf)}</b> <small>depuis le départ ({euros(bot.CAPITAL_INITIAL)})</small></div>
</div>
<div class="grille">
<div class="carte"><div class="etiq">Disponible</div><div class="chiffre">{euros(etat['liquidites'])}</div></div>
<div class="carte"><div class="etiq">Engagé en paris</div><div class="chiffre">{euros(investi)}</div></div>
</div>

<h2>💰 Gains accumulés</h2>
<div class="grille">
<div class="carte"><div class="etiq">Encaissés</div><div class="chiffre {couleur(encaisse)}">{euros(encaisse, True)}</div><small>{s['nb']} paris terminés</small></div>
<div class="carte"><div class="etiq">En cours</div><div class="chiffre {couleur(latent)}">{euros(latent, True)}</div><small>{len(etat['positions'])} pari(s) ouvert(s)</small></div>
</div>
<div class="carte" style="margin-top:10px">
<div class="etiq">Niveau de mise (grandit avec le portefeuille)</div>
<div class="niveau"><b>x{mult:.2f}</b><div class="barre"><div style="width:{100 * (mult - bot.MULT_MIN) / (bot.MULT_MAX - bot.MULT_MIN):.0f}%"></div></div><small>max x{bot.MULT_MAX:.0f}</small></div>
<small>Jusqu'à {pct(100 * risque, False)} de risque et {100 * pos_max:.0f} % du portefeuille par pari</small>
</div>

<h2>🌡️ Humeur du marché crypto</h2>
<div class="carte">
<div class="ligne" style="padding-top:0"><div><span class="chiffre">{fng if fng is not None else '–'}</span><small> /100</small><br><b>{bot.libelle_peur(fng)}</b></div>
<div class="droite"><small>{effet}</small></div></div>
<div class="humeur"><div style="left:{pos_curseur}%"></div></div>
<div class="axe"><span>Peur extrême</span><span>Neutre</span><span>Avidité extrême</span></div>
<small>Indice Peur et Avidité (alternative.me). Le bot mise un peu plus quand tout le monde panique, un peu moins dans l’euphorie.</small>
</div>

<h2>📊 Évolution</h2>
<div class="carte">{graphique(etat['courbe'], 'd')}
<div class="ligne" style="margin-top:8px"><div>Réussite</div><div class="droite"><b>{s['reussite']:.0f} %</b></div></div>
<div class="ligne"><div>Gain moyen par pari</div><div class="droite {couleur(s['gain_moy'])}"><b>{pct(s['gain_moy'])}</b></div></div>
<div class="ligne"><div>Acheter et garder</div><div class="droite {couleur(s['perf_bh'])}"><b>{pct(s['perf_bh'])}</b></div></div>
<div class="ligne"><div>Chute maximale</div><div class="droite"><b>{pct(s['dd'], False)}</b></div></div>
</div>

<h2>🧩 Par stratégie</h2>
{blocs_strat(etat['trades'])}

<h2>🎯 Paris en cours</h2>
{positions}

<h2>🧠 Dernières décisions</h2>
<div class="carte liste">{decisions}</div>

<h2>🧾 Derniers paris terminés</h2>
<div class="carte liste">{lignes_trades(etat['trades'], 15)}</div>

<h2>🔥 Portefeuille Audacieux</h2>
<div class="carte hero">
<div class="etiq">Valeur totale</div>
<div class="valeur">{euros(sa['valeur']) if sa else '–'}</div>
<div class="{couleur(sa['perf'] if sa else 0)}"><b>{pct(sa['perf']) if sa else ''}</b> <small>depuis le départ · {sa['nb'] if sa else 0} paris terminés · réussite {sa['reussite'] if sa else 0:.0f} %</small></div>
</div>
{graphique(etat_aud['courbe'], 'a') if etat_aud else ''}
{blocs_strat(etat_aud['trades']) if etat_aud else ''}
<h2>🎯 Paris en cours (Audacieux)</h2>
{bloc_positions(etat_aud, donnees) if etat_aud else ''}
<h2>🧠 Dernières décisions (Audacieux)</h2>
<div class="carte liste">{bloc_decisions(etat_aud) if etat_aud else ''}</div>
<h2>🧾 Derniers paris terminés (Audacieux)</h2>
<div class="carte liste">{lignes_trades(etat_aud['trades'], 15) if etat_aud else ''}</div>

<h2>🚦 Feu vert pour l'argent réel ? (Prudent)</h2>
<div class="carte">{feu}
<div class="verdict {'pos' if ok_total else ''}">{'Toutes les conditions sont remplies : on peut discuter d’un petit essai réel.' if ok_total else 'Pas encore d’argent réel : toutes les cases doivent être cochées.'}</div></div>

<h2>🔁 Test historique ({sb['jours']:.0f} derniers jours)</h2>
<div class="carte">
<div class="grille" style="margin-bottom:10px">
<div><div class="etiq">Bot</div><div class="chiffre {couleur(sb['perf'])}">{pct(sb['perf'])}</div></div>
<div><div class="etiq">Acheter et garder</div><div class="chiffre {couleur(sb['perf_bh'])}">{pct(sb['perf_bh'])}</div></div>
<div><div class="etiq">🧺 Mixte</div><div class="chiffre {couleur(sb['perf_mixte'])}">{pct(sb['perf_mixte'])}</div></div>
</div>
{graphique(bt['courbe'], 'b')}
{blocs_strat(bt['trades'])}
<small>{sb['nb']} paris · réussite {sb['reussite']:.0f} % · chute max {pct(sb['dd'], False)}. Un bon test historique ne garantit rien : seul le test en direct compte.</small>
<details><summary>Voir les paris simulés</summary><div class="liste">{lignes_trades(bt['trades'], 40)}</div></details>
</div>
<div class="carte">
<div class="etiq">🔥 Audacieux sur la même période</div>
<div class="chiffre {couleur(sba['perf'])}">{pct(sba['perf'])}</div>
<small>{sba['nb']} paris · réussite {sba['reussite']:.0f} % · chute max {pct(sba['dd'], False)}</small>
{blocs_strat(bt_aud['trades'])}
</div>

</body></html>"""
    os.makedirs(SITE, exist_ok=True)
    with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("Tableau de bord généré :", os.path.join(SITE, "index.html"))


def prix_fmt(v):
    s = f"{v:,.2f}" if v >= 10 else f"{v:,.4f}"   # 4 décimales pour les petites cryptos (DOGE, ADA…)
    return s.replace(",", " ").replace(".", ",")


if __name__ == "__main__":
    generer()
