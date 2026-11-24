"""Build V07 by making the complete Heyzine journal the focus of chantier.html."""

import build_v06 as base


ROOT = base.ROOT
FLIPBOOK_URL = base.FLIPBOOK_URL
PDF_PATH = base.PDF_PATH

base.PROCESS_MAIN = f'''<main id="contenu">
  <header class="page-title page-width"><p class="eyebrow">Journal d’une rénovation réelle · Salle de bains</p><h1>Une salle de bains terminée ne raconte pas tout le chantier.</h1><p class="page-lede">Ce flipbook suit le remplacement d’une baignoire par une douche, de la rencontre aux contrôles finaux. Il permet de parcourir les étapes d’une rénovation réelle et de voir le travail qui disparaît derrière les murs et les finitions.</p></header>
  <section class="section page-width flipbook-feature" aria-labelledby="flipbook-heading"><div class="flipbook-feature__heading"><p class="eyebrow">Le journal complet · 14 pages</p><h2 id="flipbook-heading">Les règles de l’art — Journal d’une rénovation de salle de bains.</h2><p>Feuilletez le chantier à votre rythme. Le récit montre les choix faits dans cette pièce et les gestes qui préparent le résultat visible.</p></div><div class="flipbook-viewer"><iframe class="flipbook-viewer__frame" src="{FLIPBOOK_URL}" title="Flipbook Les règles de l’art — Journal d’une rénovation de salle de bains, 14 pages" allowfullscreen="allowfullscreen" allow="clipboard-write; fullscreen" scrolling="no" loading="eager"><p>Le lecteur Heyzine ne s’affiche pas ? <a href="{FLIPBOOK_URL}" target="_blank" rel="noopener noreferrer">Ouvrir le flipbook dans un nouvel onglet</a>.</p></iframe></div><div class="flipbook-actions"><a class="button button--gold" href="{FLIPBOOK_URL}" target="_blank" rel="noopener noreferrer">Ouvrir le flipbook dans un nouvel onglet <span aria-hidden="true">↗</span></a><a class="text-link" href="{PDF_PATH}" target="_blank" rel="noopener noreferrer">Ouvrir le PDF complet <span aria-hidden="true">↗</span></a><a class="text-link" href="{PDF_PATH}" download="Journal-renovation-salle-de-bains-Clou-Cie.pdf">Télécharger le PDF · 14 pages <span aria-hidden="true">↓</span></a></div><p class="flipbook-feature__note">Ce journal suit un chantier précis. Les contraintes et les solutions ne sont pas les mêmes dans chaque salle de bains.</p></section>
  <section class="closing-cta page-width"><div><p class="eyebrow">Votre pièce, vos priorités</p><h2>Un projet commence par ce que le logement permet et ce qui compte pour vous.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Parlons-en <span aria-hidden="true">→</span></a></section>
</main>'''


def main():
    base.main()

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v07.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v06.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V06 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
            page_path.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
