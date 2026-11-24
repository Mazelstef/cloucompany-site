"""Build V12: keep the embedded gray buttons and show the active button in black."""

import build_v11 as base

ROOT = base.ROOT


def main():
    base.main()

    css = '''/* V12 — recolor the existing banner buttons without adding a second outline. */
.masthead__nav a { transition: background-color .16s ease; }
.masthead__nav a:hover {
  background-color: rgba(56, 57, 55, .16);
  box-shadow: none;
}
.masthead__nav a:active,
.masthead__nav a:focus-visible,
.masthead__nav a[aria-current="location"],
.masthead__nav a[aria-current="page"]:not([href="index.html"]) {
  background-color: #292a28;
  box-shadow: none;
}
.masthead__nav a:active::after,
.masthead__nav a:focus-visible::after,
.masthead__nav a[aria-current="location"]::after,
.masthead__nav a[aria-current="page"]:not([href="index.html"])::after {
  content: attr(aria-label);
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding-inline: 6px;
  color: #fff;
  font: 700 clamp(8px, 1.03vw, 17px)/1.08 var(--sans);
  text-align: center;
  white-space: nowrap;
}
.masthead__nav a:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
'''
    (ROOT / "assets" / "css" / "v12.css").write_text(css, encoding="utf-8")

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v12.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v11.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V11 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        page_path.write_text(page, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = readme.replace("# Clou & C° — proposition indépendante V11", "# Clou & C° — proposition indépendante V12", 1)
    readme = readme.replace("Cette version locale poursuit la proposition V10 sans dépendre de Wix. Elle a été créée dans un nouveau dossier Windows ; les V01 à V10 restent intactes.", "Cette version locale poursuit la proposition V11 sans dépendre de Wix. Elle a été créée dans un nouveau dossier Windows ; les V01 à V11 restent intactes.", 1)
    readme = readme.replace(
        "Les espaces autour des séquences et des appels à l’action sont resserrés ; les titres et textes alternatifs des réalisations ne mentionnent aucun client.",
        "Les espaces autour des séquences et des appels à l’action sont resserrés ; les titres et textes alternatifs des réalisations ne mentionnent aucun client. La V12 conserve l’apparence grise des boutons intégrés au bandeau, recolore en noir le bouton actif et retire le contour doré. Le bandeau actuel contient encore les boutons dans l’image ; un export GIMP sans boutons permettra ensuite de les remplacer par de vrais boutons HTML.",
        1,
    )
    readme = readme.replace(
        "`tools/build_v11.py` reconstruit les pages antérieures puis applique les changements de navigation, d’anonymisation et de rythme. Les styles propres à cette évolution sont dans `assets/css/v11.css`.",
        "`tools/build_v12.py` reconstruit les pages antérieures puis applique le nouvel état noir du bouton actif. Les styles propres à cette évolution sont dans `assets/css/v12.css`.",
        1,
    )
    readme = readme.replace("ne change pas les dossiers Windows V01 à V10", "ne change pas les dossiers Windows V01 à V11", 1)
    readme_path.write_text(readme, encoding="utf-8")

    video_readme = ROOT / "assets" / "video" / "README.txt"
    video_text = video_readme.read_text(encoding="utf-8").replace("VIDÉOS LOCALES — PROPOSITION V11", "VIDÉOS LOCALES — PROPOSITION V12", 1)
    video_readme.write_text(video_text, encoding="utf-8")


if __name__ == "__main__":
    main()
