"""Build V09 with one clear flipbook action and one secondary PDF download."""

import re
import build_v08 as base


ROOT = base.ROOT
FLIPBOOK_URL = "https://heyzine.com/flip-book/75f13acf97.html"
PDF_PATH = "assets/documents/journal-renovation-salle-de-bains.pdf"

OLD_HOME_LINK = '<a class="text-link" href="chantier.html">Suivre une rénovation réelle, étape par étape <span aria-hidden="true">→</span></a>'
NEW_HOME_LINK = '<a class="text-link" href="chantier.html">Voir le journal de chantier <span aria-hidden="true">→</span></a>'
NEW_ACTIONS = f'''<div class="flipbook-actions"><a class="button button--gold" href="{FLIPBOOK_URL}" target="_blank" rel="noopener noreferrer" aria-label="Feuilleter le flipbook complet en ligne, 14 pages">Feuilleter le flipbook <span aria-hidden="true">↗</span></a><a class="text-link" href="{PDF_PATH}" download="Journal-renovation-salle-de-bains-Clou-Cie.pdf">Télécharger le PDF complet · 14 pages <span aria-hidden="true">↓</span></a></div>'''


def main():
    base.main()

    home_path = ROOT / "index.html"
    home = home_path.read_text(encoding="utf-8")
    if home.count(OLD_HOME_LINK) != 1:
        raise RuntimeError("The home journal link was not found exactly once")
    home_path.write_text(home.replace(OLD_HOME_LINK, NEW_HOME_LINK, 1), encoding="utf-8")

    page_path = ROOT / "chantier.html"
    page = page_path.read_text(encoding="utf-8")
    actions_pattern = r'<div class="flipbook-actions">.*?</div>'
    page, count = re.subn(actions_pattern, NEW_ACTIONS, page, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError("The flipbook actions group was not found exactly once")
    if page.count("Ouvrir le PDF complet"):
        raise RuntimeError("Old duplicated flipbook actions remain on chantier.html")
    page_path.write_text(page, encoding="utf-8")

    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        page = page.replace('>Le chantier</a>', '>Journal</a>')
        page = page.replace('>Le chantier en coulisses</a>', '>Journal de chantier</a>')
        stylesheet_link = '  <link rel="stylesheet" href="assets/css/v09.css">\n'
        previous_link = '  <link rel="stylesheet" href="assets/css/v08.css">\n'
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V08 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        page_path.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
