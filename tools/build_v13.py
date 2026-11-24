"""Build V13: use the clean V15 banner and real, accessible HTML navigation buttons."""

import html
import re
import shutil

import build_v12 as base

ROOT = base.ROOT
SUPPLIED_BANNER = ROOT / "assets" / "images" / "Bandeau superieur V15 2026_11_10 - calques PSD.png"
WEB_BANNER = ROOT / "assets" / "images" / "bandeau-superieur-v15-sans-boutons.png"
OLD_BANNER_SRC = "assets/images/bandeau-superieur-v15.png"
NEW_BANNER_SRC = "assets/images/bandeau-superieur-v15-sans-boutons.png"

LABELS = {
    "index.html": "Accueil",
    "savoir-faire.html": "Nos services",
    "cuisines.html": "Cuisines",
    "salles-de-bains.html": "Salles de bains",
    "galerie.html": "Réalisations",
    "a-propos.html": "À propos",
    "contact.html": "Contact",
    "contact.html#demander-un-devis": "Demander un devis",
}


def update_banner_navigation(page, page_name):
    nav_pattern = re.compile(r'(<nav class="masthead__nav"[^>]*>)(.*?)(</nav>)', re.S)
    nav_match = nav_pattern.search(page)
    if not nav_match:
        raise RuntimeError(f"Banner navigation not found in {page_name}")

    anchor_pattern = re.compile(r'<a href="([^"]+)"([^>]*)>(.*?)</a>', re.S)

    def render_anchor(match):
        href, attrs = match.group(1), match.group(2)
        if href not in LABELS:
            raise RuntimeError(f"Unexpected banner link {href!r} in {page_name}")
        return f'<a href="{href}"{attrs}>{html.escape(LABELS[href])}</a>'

    inner, count = anchor_pattern.subn(render_anchor, nav_match.group(2))
    if count != len(LABELS):
        raise RuntimeError(f"Expected {len(LABELS)} banner links in {page_name}; found {count}")
    return page[:nav_match.start(2)] + inner + page[nav_match.end(2):]


def main():
    base.main()

    if not SUPPLIED_BANNER.is_file():
        raise FileNotFoundError(f"Patrick's clean banner PNG is missing: {SUPPLIED_BANNER}")
    shutil.copy2(SUPPLIED_BANNER, WEB_BANNER)

    css = '''/* V13 — real navigation buttons over Patrick’s banner without baked-in buttons. */
.masthead .masthead__nav a {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 0;
  padding-inline: 6px;
  overflow: hidden;
  border: 1px solid #969797;
  border-radius: 999px;
  background: linear-gradient(180deg, #f6f6f5 0%, #dedfdf 52%, #c6c7c7 100%);
  box-shadow: inset 0 1px 1px rgba(255,255,255,.9), 0 1px 2px rgba(0,0,0,.16);
  color: #202120;
  font: 700 clamp(8px, 1.03vw, 17px)/1.08 var(--sans);
  text-align: center;
  text-decoration: none;
  white-space: nowrap;
  transition: background-color .16s ease, color .16s ease, box-shadow .16s ease;
}
.masthead .masthead__nav a:hover:not([aria-current]) {
  background: linear-gradient(180deg, #e8e9e8 0%, #d0d1d0 100%);
}
.masthead .masthead__nav a:active,
.masthead .masthead__nav a[aria-current="location"],
.masthead .masthead__nav a[aria-current="page"] {
  border-color: #202120;
  background: #202120;
  box-shadow: inset 0 1px 2px rgba(0,0,0,.35);
  color: #fff;
}
.masthead .masthead__nav a:focus-visible {
  outline: 2px solid #202120;
  outline-offset: 2px;
}
.masthead .masthead__nav a:active::after,
.masthead .masthead__nav a:focus-visible::after,
.masthead .masthead__nav a[aria-current="location"]::after,
.masthead .masthead__nav a[aria-current="page"]::after {
  content: none !important;
  display: none !important;
}
@media (prefers-reduced-motion: reduce) {
  .masthead .masthead__nav a { transition: none; }
}
'''
    (ROOT / "assets" / "css" / "v13.css").write_text(css, encoding="utf-8")

    previous_link = '  <link rel="stylesheet" href="assets/css/v12.css">\n'
    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v13.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        page = page.replace(OLD_BANNER_SRC, NEW_BANNER_SRC)
        page = update_banner_navigation(page, page_path.name)
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V12 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        page_path.write_text(page, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = readme.replace(
        "# Clou & C° — proposition indépendante V12",
        "# Clou & C° — proposition indépendante V13",
        1,
    )
    readme = readme.replace(
        "Cette version locale poursuit la proposition V11",
        "Cette version locale poursuit la proposition V12",
        1,
    )
    v13_direction_note = "La V13 utilise un bandeau sans boutons intégrés et de vrais liens HTML : les boutons sont gris avec un texte noir au repos, puis noirs avec un texte blanc lorsqu’ils sont actifs."
    readme = readme.replace(
        "La V12 conserve l’apparence grise des boutons intégrés au bandeau, recolore en noir le bouton actif et retire le contour doré. Le bandeau actuel contient encore les boutons dans l’image ; un export GIMP sans boutons permettra ensuite de les remplacer par de vrais boutons HTML.",
        v13_direction_note,
        1,
    )
    readme = readme.replace(
        "La V12 conserve l’apparence grise des boutons intégrés au bandeau, recolore en noir le bouton actif et retire le contour doré. Le bandeau actuel contient encore les boutons dans l’image ; un export GIMP sans boutons permettra ensuite de les remplacer par de vrais boutons HTML.",
        "",
    )
    readme = re.sub(
        rf"(?:{re.escape(v13_direction_note)}\s*){{2,}}",
        v13_direction_note + " ",
        readme,
    )
    readme = readme.replace(
        "- Bandeau V15 : `assets/images/bandeau-superieur-v15.png`.",
        "- Bandeau V15 sans boutons : `assets/images/bandeau-superieur-v15-sans-boutons.png`, copie web du PNG fourni par Patrick.",
        1,
    )
    readme = readme.replace(
        "Le visuel V15 du 7 novembre 2026 est utilisé tel quel, exporté depuis le XCF fourni vers `assets/images/bandeau-superieur-v15.png` (1920 × 946 px). Les liens du menu sont positionnés sur les boutons du bandeau. Le menu textuel sert de navigation sur petit écran.",
        "Le bandeau V15 sans boutons fourni par Patrick le 10 novembre 2026 est copié vers `assets/images/bandeau-superieur-v15-sans-boutons.png` (1920 × 946 px). Sur ordinateur, huit liens HTML reprennent la place des anciens boutons : gris avec lettres noires au repos, noir avec lettres blanches pour la page active. Le menu textuel sert de navigation sur petit écran.",
        1,
    )
    readme = readme.replace(
        "ne sont pas disponibles dans cette V11 ; le bandeau fixe reste visible.",
        "ne sont pas disponibles dans cette V13 ; le bandeau fixe reste visible.",
        1,
    )
    readme = readme.replace(
        "`tools/build_v12.py` reconstruit les pages antérieures puis applique le nouvel état noir du bouton actif. Les styles propres à cette évolution sont dans `assets/css/v12.css`.",
        "`tools/build_v13.py` reconstruit les pages antérieures puis copie le PNG de Patrick et crée les boutons HTML. Les styles du bandeau sont dans `assets/css/v13.css`.",
        1,
    )
    readme = readme.replace(
        "ne change pas les dossiers Windows V01 à V11",
        "ne change pas les dossiers Windows V01 à V12",
        1,
    )
    readme_path.write_text(readme, encoding="utf-8")

    video_readme = ROOT / "assets" / "video" / "README.txt"
    video_text = video_readme.read_text(encoding="utf-8").replace(
        "VIDÉOS LOCALES — PROPOSITION V12",
        "VIDÉOS LOCALES — PROPOSITION V13",
        1,
    )
    video_readme.write_text(video_text, encoding="utf-8")


if __name__ == "__main__":
    main()
