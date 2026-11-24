"""Build V11: clearer navigation, page journeys, spacing, and anonymous project labels."""

import re
import build_v10 as base

ROOT = base.ROOT


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected one {label}; found {count}")
    return text.replace(old, new, 1)


def set_banner_current(page, page_name):
    pattern = r'(<nav class="masthead__nav"[^>]*>)(.*?)(</nav>)'
    match = re.search(pattern, page, flags=re.S)
    if not match:
        raise RuntimeError(f"Banner navigation not found in {page_name}")

    def mark_link(anchor):
        href, attrs = anchor.group(1), anchor.group(2)
        attrs = re.sub(r'\saria-current="[^"]*"', "", attrs)
        if href == page_name:
            attrs += ' aria-current="page"'
        return f'<a href="{href}"{attrs}>'

    inner = re.sub(r'<a href="([^"]+)"([^>]*)>', mark_link, match.group(2))
    return page[:match.start(2)] + inner + page[match.end(2):]


def main():
    base.main()

    template_path = ROOT / "tools" / "build_v05.py"
    template = template_path.read_text(encoding="utf-8")
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        page_path.write_text(set_banner_current(page, page_path.name), encoding="utf-8")

    home_path = ROOT / "index.html"
    home = home_path.read_text(encoding="utf-8")
    home = replace_once(home, 'href="galerie.html#cuisines"><img', 'href="cuisines.html"><img', "home kitchen card destination")
    home = replace_once(home, 'href="galerie.html#salles-de-bain"><img', 'href="salles-de-bains.html"><img', "home bathroom card destination")
    home_path.write_text(home, encoding="utf-8")

    method_path = ROOT / "savoir-faire.html"
    method = method_path.read_text(encoding="utf-8")
    method = replace_once(
        method,
        '<section class="section page-width"><div class="service-tiles service-tiles--compact">',
        '<section class="section page-width method-services-section"><div class="service-tiles service-tiles--compact">',
        "method service tiles section",
    )
    method = replace_once(
        method,
        '<section class="closing-cta page-width"><div><p class="eyebrow">Un projet à étudier</p>',
        '<section class="closing-cta page-width method-page-cta"><div><p class="eyebrow">Un projet à étudier</p>',
        "method closing callout",
    )
    method_path.write_text(method, encoding="utf-8")

    kitchen_path = ROOT / "cuisines.html"
    kitchen = kitchen_path.read_text(encoding="utf-8")
    kitchen = replace_once(
        kitchen,
        '<a class="text-link" href="galerie.html#cuisines">Voir des exemples <span aria-hidden="true">↗</span></a>',
        '<a class="text-link" href="#exemples-cuisine">Voir les deux cuisines <span aria-hidden="true">↓</span></a>',
        "kitchen hero examples link",
    )
    kitchen = replace_once(
        kitchen,
        '<section class="section page-width"><div class="section-heading"><p class="eyebrow">Des choix qui se répondent</p>',
        '<section class="section page-width kitchen-details-section"><div class="section-heading"><p class="eyebrow">Des choix qui se répondent</p>',
        "kitchen details section",
    )
    kitchen = replace_once(
        kitchen,
        '<section class="section section--soft"><div class="page-width"><div class="section-heading section-heading--row"><div><p class="eyebrow">Images de chantiers</p><h2>Deux cuisines, deux configurations.</h2></div><a class="text-link" href="galerie.html#cuisines">Voir la galerie <span aria-hidden="true">→</span></a></div>',
        '<section class="section section--soft kitchen-examples-section"><div class="page-width"><div class="section-heading kitchen-examples-heading" id="exemples-cuisine"><div><p class="eyebrow">Images de chantiers</p><h2>Deux cuisines, deux configurations.</h2></div></div>',
        "kitchen examples section and duplicate link",
    )
    kitchen_path.write_text(kitchen, encoding="utf-8")

    bathroom_path = ROOT / "salles-de-bains.html"
    bathroom = bathroom_path.read_text(encoding="utf-8")
    bathroom = replace_once(
        bathroom,
        '<section class="section section--soft"><div class="page-width"><div class="section-heading"><p class="eyebrow">Des réalisations en images</p>',
        '<section class="section section--soft bathroom-gallery-section"><div class="page-width"><div class="section-heading"><p class="eyebrow">Des réalisations en images</p>',
        "bathroom photo section",
    )
    bathroom = replace_once(
        bathroom,
        '<section class="section page-width"><div class="callout-card">',
        '<section class="section page-width bathroom-progress-section"><div class="callout-card bathroom-progress-callout">',
        "bathroom progression callout",
    )
    bathroom = replace_once(
        bathroom,
        '<a class="button button--gold" href="galerie.html#salles-de-bain-en-etapes">Voir les trois séquences <span aria-hidden="true">→</span></a>',
        '<a class="button button--light bathroom-progress-link" href="galerie.html#salles-de-bain-en-etapes">Voir les trois séquences <span aria-hidden="true">→</span></a>',
        "bathroom progression button",
    )
    bathroom_path.write_text(bathroom, encoding="utf-8")

    gallery_path = ROOT / "galerie.html"
    gallery = gallery_path.read_text(encoding="utf-8")
    gallery = replace_once(
        gallery,
        '<section class="section page-width progression-section" id="salles-de-bain-en-etapes"><div class="section-heading">',
        '<section class="section page-width progression-section"><div class="section-heading progression-heading" id="salles-de-bain-en-etapes">',
        "progression heading anchor",
    )
    gallery_path.write_text(gallery, encoding="utf-8")

    js_path = ROOT / "assets" / "js" / "site.js"
    js = js_path.read_text(encoding="utf-8")
    nav_marker = '  const primaryNav = document.querySelector("#primary-nav");\n'
    nav_logic = '''  const mastheadNav = document.querySelector(".masthead__nav");
  if (mastheadNav) {
    const links = [...mastheadNav.querySelectorAll("a[href]")];
    const currentUrl = new URL(window.location.href);
    let pageLink = null;
    let locationLink = null;
    links.forEach((link) => {
      link.removeAttribute("aria-current");
      const target = new URL(link.getAttribute("href"), window.location.href);
      if (target.pathname !== currentUrl.pathname) return;
      if (target.hash && target.hash === currentUrl.hash) locationLink = link;
      else if (!target.hash) pageLink = link;
    });
    const activeLink = locationLink || pageLink;
    if (activeLink) activeLink.setAttribute("aria-current", locationLink ? "location" : "page");
  }
'''
    js = replace_once(js, nav_marker, nav_marker + nav_logic, "banner active-state behavior")
    js_path.write_text(js, encoding="utf-8")

    css = '''/* V11 — visible navigation states and a more direct page rhythm. */
.masthead__nav a { transition: background-color .16s ease, box-shadow .16s ease; }
.masthead__nav a:hover,
.masthead__nav a:focus-visible,
.masthead__nav a[aria-current="location"],
.masthead__nav a[aria-current="page"]:not([href="index.html"]) {
  background-color: rgba(181, 139, 76, .44);
  box-shadow: inset 0 0 0 2px rgba(146, 112, 61, .76);
}
.masthead__nav a:active { background-color: rgba(146, 112, 61, .64); }
.masthead__nav a:focus-visible { outline: 3px solid var(--gold-dark); outline-offset: 2px; }
.primary-nav a[aria-current="page"] { color: var(--gold-dark); }
.primary-nav a[aria-current="page"]::after { background: var(--gold-dark); }
.nav-cta:active, .nav-cta:focus-visible { background: #e5d8c3; border-color: var(--gold); outline-color: var(--gold-dark); }

.site-v02 .method-services-section {
  padding-top: clamp(42px, 5vw, 60px);
  padding-bottom: clamp(24px, 3vw, 38px);
}
.site-v02 .method-page-cta { margin-top: 0; }

.site-v02 .kitchen-details-section {
  padding-top: clamp(50px, 6vw, 72px);
  padding-bottom: clamp(28px, 3.5vw, 44px);
}
.site-v02 .kitchen-examples-section { padding-top: clamp(36px, 4vw, 52px); }
.site-v02 .kitchen-examples-heading { scroll-margin-top: 20px; }

.site-v02 .bathroom-gallery-section { padding-bottom: clamp(28px, 3.5vw, 44px); }
.site-v02 .bathroom-progress-section { padding-block: clamp(28px, 4vw, 48px); }
.site-v02 .bathroom-progress-callout {
  background: var(--sage);
  border-left: 4px solid var(--gold);
  color: #fff;
}
.site-v02 .bathroom-progress-callout h2 { color: #fff; }
.site-v02 .bathroom-progress-callout .eyebrow { color: #f0dfc0; }
.site-v02 .bathroom-progress-callout p:not(.eyebrow) { color: #f7f5ef; }
.site-v02 .bathroom-progress-link { padding: 15px 23px; font-size: 15px; font-weight: 750; white-space: nowrap; }

.site-v02 .progression-section { margin: 0; padding-block: clamp(40px, 5vw, 62px); }
.site-v02 .progression-heading { scroll-margin-top: 20px; max-width: 900px; margin-bottom: 22px; }

@media (max-width: 720px) {
  .site-v02 .method-services-section { padding-top: 36px; padding-bottom: 24px; }
  .site-v02 .method-page-cta { margin-top: 0; }
  .site-v02 .kitchen-details-section { padding-block: 42px 28px; }
  .site-v02 .kitchen-examples-section { padding-top: 32px; }
  .site-v02 .bathroom-gallery-section { padding-bottom: 28px; }
  .site-v02 .bathroom-progress-section { padding-block: 28px; }
  .site-v02 .bathroom-progress-link { white-space: normal; }
  .site-v02 .progression-section { padding-block: 36px; }
}

@media (prefers-reduced-motion: reduce) {
  .masthead__nav a { transition: none; }
}
'''
    (ROOT / "assets" / "css" / "v11.css").write_text(css, encoding="utf-8")

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v11.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v10.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V10 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        page_path.write_text(page, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = readme.replace("# Clou & C° — proposition indépendante V10", "# Clou & C° — proposition indépendante V11", 1)
    readme = readme.replace("Cette version locale poursuit la proposition V09 sans dépendre de Wix. Elle a été créée dans un nouveau dossier Windows ; les V01 à V09 restent intactes.", "Cette version locale poursuit la proposition V10 sans dépendre de Wix. Elle a été créée dans un nouveau dossier Windows ; les V01 à V10 restent intactes.", 1)
    readme = readme.replace("La V10 corrige une coupure typographique sur la page `savoir-faire.html` et resserre l’espace entre son introduction et les étapes, avec des lignes légèrement plus compactes.", "La V10 corrige la ponctuation et resserre l’introduction de `savoir-faire.html`. La V11 ajoute un repère de couleur au bouton actif du bandeau, relie les aperçus de cuisine et de salle de bains à leurs pages dédiées, et retire les renvois redondants vers la galerie générale. Les espaces autour des séquences et des appels à l’action sont resserrés ; les titres et textes alternatifs des réalisations ne mentionnent aucun client.", 1)
    readme = readme.replace("dans cette V10 ; le bandeau fixe reste visible.", "dans cette V11 ; le bandeau fixe reste visible.", 1)
    readme = readme.replace("`tools/build_v10.py` reconstruit les pages antérieures puis ajoute les corrections typographiques et de rythme propres à cette version. Les styles propres à cette évolution sont dans `assets/css/v10.css`; le contenu juridique de travail est conservé. Le PDF du journal et le logo original sont des copies locales non modifiées. Le script ne change pas les dossiers Windows V01 à V09 ni les originaux.", "`tools/build_v11.py` reconstruit les pages antérieures puis applique les changements de navigation, d’anonymisation et de rythme. Les styles propres à cette évolution sont dans `assets/css/v11.css`. Le PDF du journal et le logo original sont des copies locales non modifiées. Le script ne change pas les dossiers Windows V01 à V10 ni les originaux.", 1)
    readme_path.write_text(readme, encoding="utf-8")

    video_readme = ROOT / "assets" / "video" / "README.txt"
    video_text = video_readme.read_text(encoding="utf-8").replace("VIDÉOS LOCALES — PROPOSITION V10", "VIDÉOS LOCALES — PROPOSITION V11", 1)
    video_readme.write_text(video_text, encoding="utf-8")


if __name__ == "__main__":
    main()
