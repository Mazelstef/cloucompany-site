"""Build V06 by extending the generated V05 pages with the real renovation journal."""

from pathlib import Path
import build_v05 as base


ROOT = base.ROOT
FLIPBOOK_URL = "https://heyzine.com/flip-book/75f13acf97.html"
PDF_PATH = "assets/documents/journal-renovation-salle-de-bains.pdf"

base.MOBILE_LINKS.insert(7, ("Le chantier", "chantier.html", "process"))
_base_footer = base.footer


def footer_with_journal_link():
    return _base_footer().replace(
        '<a href="savoir-faire.html">Savoir-faire</a>',
        '<a href="savoir-faire.html">Savoir-faire</a>'
        '<a href="chantier.html">Le chantier en coulisses</a>',
    )


base.footer = footer_with_journal_link


HOME_SECTION = '''    <section class="section page-width invisible-work-preview" aria-labelledby="invisible-work-heading">
      <div class="invisible-work-preview__copy"><p class="eyebrow">De l’inspiration au chantier</p><h2 id="invisible-work-heading">L’image donne envie. Le chantier construit sa réalité.</h2><p>Les images de magazine, de showroom ou de Pinterest peuvent donner envie. Chaque rénovation part pourtant de la pièce existante, de ses usages, de ses contraintes et du budget prévu. Préparation, réseaux, étanchéité et contrôles précèdent les finitions ; une fois les murs fermés, une grande partie de ce travail ne se voit plus.</p><a class="text-link" href="chantier.html">Suivre une rénovation réelle, étape par étape <span aria-hidden="true">→</span></a></div>
      <aside class="invisible-work-preview__note"><p class="eyebrow">Un journal de chantier</p><p><strong>Une salle de bains, de la dépose aux contrôles finaux.</strong></p><p>Les étapes racontent les choix faits dans une pièce précise, sans en faire une recette pour tous les projets.</p></aside>
    </section>
'''


PROCESS_MAIN = '''<main id="contenu">
  <header class="page-title page-width"><p class="eyebrow">Journal d’une rénovation réelle · Salle de bains</p><h1>Une salle de bains terminée ne raconte pas tout le chantier.</h1><p class="page-lede">Les images d’inspiration montrent une ambiance et un résultat. La rénovation, elle, part d’une pièce existante et de ses contraintes. Avant les finitions, il faut préparer, organiser les réseaux, traiter l’étanchéité et vérifier les choix. Une partie essentielle du travail disparaît ensuite derrière les murs et les revêtements.</p></header>
  <section class="section page-width process-intro"><div><p class="eyebrow">Du rêve au projet réalisable</p><h2>Une image inspire ; chaque pièce demande son propre raisonnement.</h2><p>Dimensions, usages, évacuations, structure et enveloppe prévue influencent les solutions possibles. L’objectif n’est pas de recopier une photographie à l’identique, mais de construire un projet cohérent avec le logement et les priorités du client.</p><p>Le journal suit le remplacement d’une baignoire par une douche, dans une rénovation réelle. Il montre les étapes et les choix de ce chantier précis ; il ne constitue pas une méthode universelle ni un catalogue de produits.</p></div><aside class="process-note"><p class="eyebrow">Ce que les finitions recouvrent</p><ul><li>la préparation et la dépose ;</li><li>la structure et le passage des réseaux ;</li><li>l’étanchéité des zones sensibles ;</li><li>les réglages, essais et contrôles.</li></ul><p>Quand la pièce est livrée, ces gestes ne se voient presque plus. Ils font pourtant partie de l’histoire du résultat.</p></aside></section>
  <section class="section section--soft"><div class="page-width"><div class="section-heading"><p class="eyebrow">Les étapes, dans leur ordre</p><h2>Ce qui se passe avant et pendant les finitions.</h2><p>Le déroulement présenté correspond au chantier documenté ; l’ordre et les solutions varient selon les lieux et les travaux.</p></div><div class="process-steps">
    <article class="process-step"><span>01</span><h3>Préparer et déposer</h3><p>Protéger les lieux, retirer l’ancien équipement et évacuer les matériaux. La dépose révèle les supports et les contraintes à traiter avant de reconstruire.</p><small>Le chantier se découvre.</small></article>
    <article class="process-step"><span>02</span><h3>Structurer et organiser les réseaux</h3><p>Prévoir l’ossature, le plafond, l’électricité, la ventilation, l’alimentation en eau et les évacuations avant de refermer les parois.</p><small>Ce qui sera caché se vérifie avant fermeture.</small></article>
    <article class="process-step"><span>03</span><h3>Étancher et préparer les supports</h3><p>Dans la douche, les jonctions, traversées et évacuations sont traitées avant la faïence. Les niveaux et l’écoulement font partie des vérifications du chantier.</p><small>Après le carrelage, ces détails deviennent inaccessibles.</small></article>
    <article class="process-step"><span>04</span><h3>Installer, finir et contrôler</h3><p>Receveur, faïence et équipements donnent son apparence à la pièce. Les raccordements, écoulements, niveaux et fonctions sont contrôlés avant la réception.</p><small>Le résultat visible arrive à la fin.</small></article>
  </div></div></section>
  <section class="section page-width"><div class="process-choice"><div><p class="eyebrow">Un exemple du journal</p><h2>Le receveur se choisit aussi selon ce que la pièce permet.</h2><p>Dans cette rénovation, la hauteur disponible pour l’évacuation a guidé le choix : le receveur a été posé sur plots. Une autre pièce peut demander une configuration différente.</p></div><div class="process-choice__mark" aria-hidden="true"><span>Choix</span><strong>Évacuation<br>→ pose</strong><span>Vérifier avant de fermer</span></div></div></section>
  <section class="section section--soft"><div class="page-width process-document-card"><img src="assets/images/journal/couverture-regles-de-l-art.png" alt="Couverture du journal Les règles de l’art, consacré à une rénovation de salle de bains" loading="lazy"><div class="process-document-card__copy"><p class="eyebrow">Le récit complet · 14 pages</p><h2>Les règles de l’art — Journal d’une rénovation de salle de bains.</h2><p>Le flipbook retrace la transformation depuis la préparation jusqu’aux finitions et aux contrôles. Il donne à voir, au fil du chantier, ce qui finit par disparaître sous la pièce achevée.</p><div class="process-document-card__actions"><a class="button button--gold" href="''' + FLIPBOOK_URL + '''" target="_blank" rel="noopener noreferrer">Feuilleter le flipbook <span aria-hidden="true">↗</span></a><a class="text-link" href="''' + PDF_PATH + '''" target="_blank" rel="noopener noreferrer">Ouvrir le PDF complet <span aria-hidden="true">↗</span></a><a class="text-link" href="''' + PDF_PATH + '''" download="Journal-renovation-salle-de-bains-Clou-Cie.pdf">Télécharger les 14 pages <span aria-hidden="true">↓</span></a></div></div></section>
  <section class="closing-cta page-width"><div><p class="eyebrow">Votre pièce, vos priorités</p><h2>Un projet commence par ce que le logement permet et ce qui compte pour vous.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Parlons-en <span aria-hidden="true">→</span></a></section>
</main>'''


def main():
    base.main()

    process_page = base.document(
        "chantier.html",
        "Ce que le chantier cache | Clou & C°",
        "Le journal d’une rénovation réelle de salle de bains : préparation, structure, réseaux, étanchéité, finitions et contrôles.",
        "process",
        PROCESS_MAIN,
    )
    (ROOT / "chantier.html").write_text(process_page, encoding="utf-8")

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v06.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v05.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V05 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        if page_path.name == "index.html":
            home_marker = '    <section class="section page-width" aria-labelledby="home-services">'
            if page.count(home_marker) != 1:
                raise RuntimeError("The unique home services section marker was not found")
            page = page.replace(home_marker, HOME_SECTION + home_marker, 1)
        page_path.write_text(page, encoding="utf-8")

    sitemap_path = ROOT / "sitemap.xml"
    sitemap = sitemap_path.read_text(encoding="utf-8")
    process_url = f"  <url><loc>{base.BASE_URL}/chantier.html</loc></url>\n"
    if "/chantier.html" not in sitemap:
        sitemap = sitemap.replace("</urlset>", process_url + "</urlset>")
        sitemap_path.write_text(sitemap, encoding="utf-8")


if __name__ == "__main__":
    main()
