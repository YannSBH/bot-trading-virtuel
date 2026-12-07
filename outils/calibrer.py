"""
Calibrage des réglages du bot, avec une méthode anti « sur-ajustement ».

On coupe l'historique (~4 mois de bougies 4 h) en deux moitiés :
  - 1re moitié = APPRENTISSAGE : on y teste toutes les combinaisons de réglages ;
  - 2e moitié  = VÉRIFICATION : période que les réglages n'ont jamais « vue ».
Un bon réglage doit gagner sur les DEUX moitiés. On classe donc par le moins bon
des deux résultats (un réglage qui brille sur une moitié et perd sur l'autre est rejeté).

Usage : python outils/calibrer.py actions   (ou crypto)
Résultat : outils/calibrage_actions.md (ou calibrage_crypto.md)
"""

import itertools
import os
import sys
import time

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, "actions"))

MARCHE = sys.argv[1] if len(sys.argv) > 1 else "actions"
if MARCHE == "actions":
    import bot_actions
    bot = bot_actions.configurer()
else:
    import bot
    bot.charger_peur()

STOPS = [1.5, 2.0, 2.5, 3.0]
OBJECTIFS = [2.0, 3.0, 4.0, 6.0]
DUREES = [18, 30, 60]
JEUX = {
    "toutes": set(bot.STRATEGIES),
    "sans rebond": set(bot.STRATEGIES) - {"rebond"},
    "hausse seule": {"tendance", "cassure", "rebond"},
    "tendance ↑↓": {"tendance", "tendance_baisse"},
    "tendance ↑ seule": {"tendance"},
}
MIN_TRADES = 4      # en dessous, une moitié ne prouve rien


def tester(brut_app, brut_tout, t_milieu):
    """Rejoue le bot Prudent sur chaque moitié, avec les réglages actuels du module."""
    don_app = {a: bot.preparer(b) for a, b in brut_app.items()}
    don_tout = {a: bot.preparer(b) for a, b in brut_tout.items()}
    t0 = max(d["b"][bot.CHAUFFE]["t"] for d in don_app.values())
    app = bot.stats(bot.avancer(bot.etat_neuf(t0, don_app), don_app, bot.issues_signaux(don_app)))
    ver = bot.stats(bot.avancer(bot.etat_neuf(t_milieu, don_tout), don_tout, bot.issues_signaux(don_tout)))
    return app, ver


def main():
    debut = time.time()
    brut = {}
    for a, p in bot.PAIRES.items():
        try:
            b = bot.telecharger(p)
            if len(b) > bot.CHAUFFE + 100:
                brut[a] = b
        except Exception as e:
            print(f"⚠️ {a} ignoré : {e}")
    n = min(len(b) for b in brut.values())
    brut = {a: b[-n:] for a, b in brut.items()}             # même période pour tous
    coupe = bot.CHAUFFE + (n - bot.CHAUFFE) // 2
    brut_app = {a: b[:coupe] for a, b in brut.items()}
    t_milieu = max(b[coupe - 1]["t"] for b in brut.values())
    jours = lambda k: k * bot.INTERVALLE_MIN / 1440
    print(f"{len(brut)} actifs · apprentissage {jours(coupe - bot.CHAUFFE):.0f} j · vérification {jours(n - coupe):.0f} j")

    actuel = (bot.STOP_ATR, bot.OBJECTIF_ATR, bot.DUREE_MAX, set(bot.STRATEGIES_ACTIVES))
    resultats = []
    for stop, obj, duree, (nom_jeu, jeu) in itertools.product(STOPS, OBJECTIFS, DUREES, JEUX.items()):
        bot.STOP_ATR, bot.OBJECTIF_ATR, bot.DUREE_MAX, bot.STRATEGIES_ACTIVES = stop, obj, duree, jeu
        app, ver = tester(brut_app, brut, t_milieu)
        assez = app["nb"] >= MIN_TRADES and ver["nb"] >= MIN_TRADES
        score = min(app["perf"] - app["perf_bh"], ver["perf"] - ver["perf_bh"]) if assez else -999
        resultats.append({"stop": stop, "obj": obj, "duree": duree, "jeu": nom_jeu,
                          "app": app, "ver": ver, "score": score,
                          "robuste": assez and app["perf"] > 0 and ver["perf"] > 0
                          and app["perf"] > app["perf_bh"] and ver["perf"] > ver["perf_bh"]})
    bot.STOP_ATR, bot.OBJECTIF_ATR, bot.DUREE_MAX, bot.STRATEGIES_ACTIVES = actuel
    app_act, ver_act = tester(brut_app, brut, t_milieu)

    resultats.sort(key=lambda r: r["score"], reverse=True)
    robustes = [r for r in resultats if r["robuste"]]

    def ligne(nom, app, ver, extra=""):
        return (f"| {nom} | {app['perf']:+.1f} % ({app['nb']}) | {ver['perf']:+.1f} % ({ver['nb']}) | "
                f"{ver['dd']:.1f} % |{extra}")

    tete = ("| Réglage | Apprentissage (paris) | Vérification (paris) | Chute max vérif. |\n"
            "|---|---|---|---|")
    lignes = [ligne(f"stop {r['stop']} · objectif {r['obj']} · {r['duree'] * bot.INTERVALLE_MIN // 1440} j max · {r['jeu']}"
                    + (" ✅" if r["robuste"] else ""), r["app"], r["ver"]) for r in resultats[:15]]
    duree_act = actuel[2] * bot.INTERVALLE_MIN // 1440
    texte = f"""# 🎯 Calibrage du bot — {MARCHE}

{len(brut)} actifs · {len(resultats)} combinaisons testées · {time.time() - debut:.0f} s
Apprentissage : {jours(coupe - bot.CHAUFFE):.0f} jours · Vérification (jamais vue) : {jours(n - coupe):.0f} jours

**Acheter et garder** : {app_act['perf_bh']:+.1f} % (apprentissage) · {ver_act['perf_bh']:+.1f} % (vérification)

## Réglages actuels

{tete}
{ligne(f"stop {actuel[0]} · objectif {actuel[1]} · {duree_act} j max · actuel", app_act, ver_act)}

## Meilleurs réglages (classés par la moins bonne des deux moitiés, comparée à « acheter et garder »)

{tete}
{chr(10).join(lignes)}

✅ = gagne ET bat « acheter et garder » sur les deux moitiés, avec au moins {MIN_TRADES} paris chacune.
**{len(robustes)} réglage(s) robuste(s)** sur {len(resultats)}.

⚠️ 4 mois d'historique, c'est court : un réglage robuste ici reste à confirmer en direct.
"""
    sortie = os.path.join(RACINE, "outils", f"calibrage_{MARCHE}.md")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(texte)
    print(texte)


if __name__ == "__main__":
    main()
