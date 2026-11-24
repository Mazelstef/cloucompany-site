"""Build V14: compact the footer and use the supplied Clou & Cie + Monsieur Clou mark."""

import re
import shutil

import build_v13 as base

ROOT = base.ROOT
SUPPLIED_MARK = ROOT.parent / "LOGO + MR CLOU.png"
WEB_MARK = ROOT / "assets" / "images" / "identite" / "logo-clou-cie-monsieur-clou.png"
MARK_SRC = "assets/images/identite/logo-clou-cie-monsieur-clou.png"

OLD_DISCOVERY = (
    '<div><h2>Découvrir</h2>'
    '<a href="cuisines.html">Cuisines</a>'
    '<a href="salles-de-bains.html">Salles de bains</a>'
    '<a href="galerie.html">Réalisations</a>'
    '<a href="videotheque.html">Vidéothèque</a>'
    '<a href="conception-3d.html">Proposition 3D</a>'
    '<a href="savoir-faire.html">Savoir-faire</a>'
    '<a href="chantier.html">Journal de chantier</a>'
    '<a href="assurances.html">Assurances</a></div>'
)
NEW_DISCOVERY = (
    '<div class="footer-discover"><h2>Découvrir</h2>'
    '<nav class="footer-discover__links" aria-label="Découvrir">'
    '<a href="cuisines.html">Cuisines</a>'
    '<a href="salles-de-bains.html">Salles de bains</a>'
    '<a href="galerie.html">Réalisations</a>'
    '<a href="videotheque.html">Vidéothèque</a>'
    '<a href="conception-3d.html">Proposition 3D</a>'
    '<a href="savoir-faire.html">Savoir-faire</a>'
    '<a href="chantier.html">Journal de chantier</a>'
    '<a href="assurances.html">Assurances</a></nav></div>'
)


def update_readme():
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = readme.replace(
        "# Clou & C° — proposition indépendante V13",
        "# Clou & C° — proposition indépendante V14",
        1,
    )
    readme = readme.replace(
        "Cette version locale poursuit la proposition V12",
        "Cette version locale poursuit la proposition V13",
        1,
    )
    v13_note = (
        "La V13 utilise un bandeau sans boutons intégrés et de vrais liens HTML : les boutons sont "
        "gris avec un texte noir au repos, puis noirs avec un texte blanc lorsqu’ils sont actifs."
    )
    v14_note = (
        "La V14 resserre le pied de page en répartissant les liens « Découvrir » sur deux colonnes. "
        "Partout où la marque Clou & Cie apparaît sous forme de logo, elle est accompagnée de Monsieur Clou."
    )
    readme = readme.replace(v13_note, v14_note, 1)
    readme = re.sub(rf"(?:{re.escape(v14_note)}\s*){{2,}}", v14_note + " ", readme)
    readme = readme.replace(
        "- Logo Clou & Cie fourni par Patrick : `assets/images/identite/logo-clou-cie.png`, copié sans modification et utilisé dans les emplacements de marque.",
        "- Logo Clou & Cie accompagné de Monsieur Clou, fourni par Patrick : `assets/images/identite/logo-clou-cie-monsieur-clou.png`. Le PNG original est conservé ; ses marges transparentes sont cadrées par CSS.",
        1,
    )
    readme = readme.replace(
        "`tools/build_v13.py` reconstruit les pages antérieures puis copie le PNG de Patrick et crée les boutons HTML. Les styles du bandeau sont dans `assets/css/v13.css`.",
        "`tools/build_v14.py` reconstruit les pages antérieures puis intègre le logo combiné et le pied de page resserré. Les styles propres à cette version sont dans `assets/css/v14.css`.",
        1,
    )
    readme = readme.replace(
        "ne change pas les dossiers Windows V01 à V12",
        "ne change pas les dossiers Windows V01 à V13",
        1,
    )
    readme_path.write_text(readme, encoding="utf-8")


def main():
    base.main()

    if not SUPPLIED_MARK.is_file():
        raise FileNotFoundError(f"Patrick's combined logo PNG is missing: {SUPPLIED_MARK}")
    shutil.copy2(SUPPLIED_MARK, WEB_MARK)

    css = '''/* V14 — compact footer links and crop the supplied transparent brand canvas in CSS. */
.site-v02 .brand-lockup {
  position: relative;
  display: block;
  width: 100%;
  aspect-ratio: 956 / 416;
  overflow: hidden;
  flex: none;
}
.site-v02 .brand-lockup__image {
  position: absolute;
  top: -54.09%;
  left: -94.14%;
  display: block;
  width: 200.84% !important;
  max-width: none !important;
  max-height: none !important;
  height: auto !important;
  object-fit: initial !important;
}
.site-v02 .nav-brand--image .brand-lockup--compact { width: 100%; }
.site-v02 .footer-brand .nav-brand--image { width: min(100%, 190px); }
.site-v02 .about-mark--image .brand-lockup--about { width: min(100%, 380px); }

.site-footer .footer-top {
  grid-template-columns: 1.2fr 1fr 1fr;
  gap: 26px;
  padding-block: 28px 22px;
}
.site-footer .footer-top > div { gap: 6px; }
.site-footer .footer-top h2 { margin-bottom: 3px; }
.footer-discover__links {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px 16px;
}

@media (max-width: 700px) {
  .site-v02 .nav-brand--image { width: 112px; }
  .site-v02 .footer-brand .nav-brand--image { width: min(100%, 160px); }
  .site-v02 .about-mark--image .brand-lockup--about { width: min(100%, 330px); }
  .site-footer .footer-top { gap: 22px 18px; padding-block: 24px 20px; }
}
'''
    (ROOT / "assets" / "css" / "v14.css").write_text(css, encoding="utf-8")

    old_mark_src = "assets/images/identite/logo-clou-cie.png"
    nav_old = (
        '<a class="nav-brand nav-brand--image" href="index.html" '
        'aria-label="Clou &amp; Cie, accueil">'
        f'<img src="{MARK_SRC}" alt=""></a>'
    )
    nav_new = (
        '<a class="nav-brand nav-brand--image" href="index.html" '
        'aria-label="Clou &amp; Cie et Monsieur Clou, accueil">'
        f'<span class="brand-lockup brand-lockup--compact" aria-hidden="true">'
        f'<img class="brand-lockup__image" src="{MARK_SRC}" alt=""></span></a>'
    )
    about_old = f'<img src="{MARK_SRC}" alt="Logo Clou &amp; Cie">'
    about_new = (
        f'<span class="brand-lockup brand-lockup--about" role="img" '
        f'aria-label="Logo Clou &amp; Cie accompagné de Monsieur Clou">'
        f'<img class="brand-lockup__image" src="{MARK_SRC}" alt=""></span>'
    )

    previous_link = '  <link rel="stylesheet" href="assets/css/v13.css">\n'
    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v14.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        page = page.replace(old_mark_src, MARK_SRC)
        page = page.replace(nav_old, nav_new)
        page = page.replace(about_old, about_new)
        page = page.replace(OLD_DISCOVERY, NEW_DISCOVERY)
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V13 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        if page.count(MARK_SRC) < 2:
            raise RuntimeError(f"Expected combined brand marks were not found in {page_path.name}")
        page_path.write_text(page, encoding="utf-8")

    update_readme()

    video_readme = ROOT / "assets" / "video" / "README.txt"
    video_text = video_readme.read_text(encoding="utf-8").replace(
        "VIDÉOS LOCALES — PROPOSITION V13",
        "VIDÉOS LOCALES — PROPOSITION V14",
        1,
    )
    video_readme.write_text(video_text, encoding="utf-8")


if __name__ == "__main__":
    main()
