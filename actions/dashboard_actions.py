"""
Tableau de bord du bot ACTIONS : même page que pour la crypto,
publiée à l'adresse …/bot-trading-virtuel/actions/
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot_actions  # noqa: E402

bot_actions.configurer()
import dashboard  # noqa: E402  (le tableau de bord crypto, réutilisé tel quel)

dashboard.SITE = os.path.join(bot_actions.RACINE, "site", "actions")

if __name__ == "__main__":
    dashboard.generer()
    page = os.path.join(dashboard.SITE, "index.html")
    with open(page, encoding="utf-8") as f:
        html = f.read()
    # L'indice Peur et Avidité ne concerne que la crypto : on retire ce bloc
    html = re.sub(r"<h2>🌡️ Humeur du marché crypto</h2>.*?(?=<h2>)", "", html, flags=re.S)
    html = (html.replace("<title>Bot Trading</title>", "<title>Bot Actions</title>")
                .replace("<h1>📈 Bot de trading virtuel</h1>",
                         '<h1>📊 Bot de trading virtuel · Actions</h1>'
                         '<div class="sous"><a href="../" style="color:var(--accent)">← Voir le bot crypto</a></div>'))
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
