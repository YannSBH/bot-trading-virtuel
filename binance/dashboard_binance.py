"""
Tableau de bord du bot BINANCE : même page que pour Kraken,
publiée à l'adresse …/bot-trading-virtuel/binance/
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot_binance  # noqa: E402

bot_binance.configurer()
import dashboard  # noqa: E402  (le tableau de bord Kraken, réutilisé tel quel)

dashboard.SITE = os.path.join(bot_binance.RACINE, "site", "binance")

if __name__ == "__main__":
    dashboard.generer()
    page = os.path.join(dashboard.SITE, "index.html")
    with open(page, encoding="utf-8") as f:
        html = f.read()
    html = (html.replace("<title>Bot Trading</title>", "<title>Bot Binance</title>")
                .replace("<h1>📈 Bot de trading virtuel</h1>",
                         '<h1>🟡 Bot de trading virtuel · Binance</h1>'
                         '<div class="sous"><a href="../" style="color:var(--accent)">← Voir le bot Kraken</a></div>'))
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
