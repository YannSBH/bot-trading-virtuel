"""
Tableau de bord du bot V2 : même page que pour la V1,
publiée à l'adresse …/bot-trading-virtuel/v2/
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot_v2  # noqa: E402

bot_v2.configurer()
sys.path.insert(0, bot_v2.RACINE)
import dashboard  # noqa: E402  (le tableau de bord V1, réutilisé tel quel)

dashboard.SITE = os.path.join(bot_v2.RACINE, "site", "v2")

if __name__ == "__main__":
    dashboard.generer()
    page = os.path.join(dashboard.SITE, "index.html")
    with open(page, encoding="utf-8") as f:
        html = f.read()
    html = (html.replace("<title>Bot Trading</title>", "<title>Bot Trading V2</title>")
                .replace("<h1>📈 Bot de trading virtuel</h1>",
                         '<h1>🛡️ Bot de trading virtuel · V2</h1>'
                         '<div class="sous"><a href="../" style="color:var(--accent)">← Voir le bot V1</a></div>'))
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
