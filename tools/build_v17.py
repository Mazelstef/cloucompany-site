from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PDF_HREF = "assets/documents/attestation-assurance-2026.pdf"


def stamp(class_name: str) -> str:
    return f'''<a class="insurance-stamp {class_name}" href="{PDF_HREF}" target="_blank" rel="noopener noreferrer" aria-label="Consulter votre garantie décennale"><img src="assets/images/identite/tampon-decennale.svg" alt="" width="560" height="360"></a>'''


def sync_stamp_markup(page: str, class_name: str) -> str:
    pattern = re.compile(r'<a class="insurance-stamp ' + re.escape(class_name) + r'"[^>]*>.*?</a>', re.S)
    replacement = stamp(class_name)
    page, count = pattern.subn(replacement, page, count=1)
    if count != 1:
        raise RuntimeError(f"Stamp link not found: {class_name}")
    return page


def add_stylesheet(page: str) -> str:
    if 'href="assets/css/v17.css"' in page:
        return page
    marker = '  <link rel="stylesheet" href="assets/css/v16.css">'
    if marker not in page:
        raise RuntimeError("V16 stylesheet reference not found")
    return page.replace(marker, marker + '\n  <link rel="stylesheet" href="assets/css/v17.css">', 1)


def update_home() -> None:
    path = ROOT / "index.html"
    page = add_stylesheet(path.read_text(encoding="utf-8"))
    if "insurance-stamp--banner" not in page:
        hero_stamp = stamp("insurance-stamp--banner")
        marker = '<main id="contenu"><section class="hero page-width">'
        if marker not in page:
            raise RuntimeError("Home hero not found")
        page = page.replace(marker, marker + hero_stamp, 1)
    page = sync_stamp_markup(page, "insurance-stamp--banner")

    # Keep the original signature where it was; the red seal now sits in the
    # white space immediately below the masthead instead of after the pitch.
    if '<div class="hero__trust">' in page:
        page, count = re.subn(
            r'<div class="hero__trust">.*?</div>',
            '<p class="hero__signature">Un interlocuteur pour un projet clair, préparé et expliqué.</p>',
            page,
            count=1,
            flags=re.S,
        )
        if count != 1:
            raise RuntimeError("Old hero assurance placement not found")
    path.write_text(page, encoding="utf-8")


def update_services() -> None:
    path = ROOT / "savoir-faire.html"
    page = add_stylesheet(path.read_text(encoding="utf-8"))
    existing = re.search(r'<section class="security-first security-first--services page-width".*?</section>', page, flags=re.S)
    old = re.search(r'<section class="section page-width method-insurance-section">.*?</section>', page, flags=re.S)
    section = f'''<section class="security-first security-first--services page-width" id="assurance-decennale" aria-labelledby="services-insurance-heading">
      {stamp("insurance-stamp--prominent")}
      <div class="security-first__copy"><p class="eyebrow">La confiance se vérifie avant le chantier</p><h2 id="services-insurance-heading">Assurance décennale : consultez l’attestation.</h2><p>Le document précise les activités déclarées, la période de validité et les limites de l’assurance. Vous pouvez vérifier le périmètre correspondant à votre projet avant le démarrage des travaux.</p><a class="text-link" href="assurances.html">Voir le détail des assurances professionnelles <span aria-hidden="true">→</span></a></div>
    </section>'''
    if existing:
        section_start, section_end = existing.span()
        page = page[:section_start] + section + page[section_end:]
    elif old:
        section_start, section_end = old.span()
        page = page[:section_start] + page[section_end:]
        marker = '<section class="section page-width method-steps-section">'
        if marker not in page:
            raise RuntimeError("Method steps section not found")
        page = page.replace(marker, section + "\n    " + marker, 1)
    else:
        raise RuntimeError("Insurance section not found")
    page = sync_stamp_markup(page, "insurance-stamp--prominent")
    path.write_text(page, encoding="utf-8")


def write_stamp_svg() -> None:
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="360" viewBox="0 0 560 360">
  <g transform="rotate(-5 280 180)" fill="none" stroke="#c32134" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="280" cy="180" r="151" stroke-width="11" stroke-dasharray="815 4 36 2 62 5 15 4"/>
    <circle cx="280" cy="180" r="133" stroke-width="3" stroke-dasharray="450 5 320 4 53 3"/>
    <rect x="18" y="128" width="524" height="104" rx="5" fill="#fffdfb" stroke-width="9"/>
    <rect x="28" y="138" width="504" height="84" rx="2" stroke-width="1.5" opacity=".8"/>
    <text x="280" y="171" fill="#c32134" stroke="none" font-family="Arial, Helvetica, sans-serif" font-size="29" font-weight="800" letter-spacing="1.5" text-anchor="middle">VOTRE GARANTIE</text>
    <text x="280" y="215" fill="#c32134" stroke="none" font-family="Arial, Helvetica, sans-serif" font-size="43" font-weight="900" letter-spacing="1" text-anchor="middle">DÉCENNALE</text>
  </g>
  <g fill="#c32134" opacity=".32">
    <circle cx="74" cy="91" r="2.3"/><circle cx="108" cy="276" r="1.7"/><circle cx="182" cy="46" r="1.8"/><circle cx="393" cy="304" r="2.2"/><circle cx="476" cy="88" r="1.6"/>
    <path d="M68 110l7-2m-4 147 8 2m381-135 8 2m-58 129 9-1M167 292l6 2m184-236 8 1" stroke="#c32134" stroke-width="2"/>
  </g>
</svg>
'''
    (ROOT / "assets" / "images" / "identite" / "tampon-decennale.svg").write_text(svg, encoding="utf-8")


def write_stylesheet() -> None:
    css = '''/* V17 — move the decade-insurance seal into the first viewport. */
.site-v02 .hero { position: relative; }
.insurance-stamp--banner {
  position: absolute;
  z-index: 3;
  top: 6px;
  right: 0;
  width: 230px;
}
.insurance-stamp { display: block; box-sizing: border-box; padding: 0; aspect-ratio: auto; height: auto; border: 0; border-radius: 0; background: transparent; box-shadow: none; cursor: pointer; transform-origin: center; transition: transform 220ms cubic-bezier(.2,.8,.2,1), filter 220ms ease; }
.insurance-stamp img { display: block; width: 100%; height: auto; }
.insurance-stamp:hover, .insurance-stamp:focus-visible { transform: translateY(-5px) rotate(1deg) scale(1.055); filter: drop-shadow(0 8px 6px rgb(115 24 31 / 28%)); }
.insurance-stamp:focus-visible { outline: 3px solid #98282c; outline-offset: 4px; }
.security-first {
  box-sizing: border-box;
  display: grid;
  grid-template-columns: 208px minmax(0, 1fr);
  align-items: center;
  gap: clamp(22px, 4vw, 46px);
  margin: 0 auto 4px;
  padding: 18px clamp(18px, 3vw, 34px);
  border-left: 5px solid #a62f32;
  background: #f7f0ed;
}
.security-first__copy { max-width: 930px; }
.security-first__copy .eyebrow { margin: 0 0 6px; color: #98282c; }
.security-first__copy h2 { margin: 0 0 8px; font: 500 clamp(25px, 3.2vw, 37px)/1.15 var(--v02-serif, Georgia, serif); }
.security-first__copy p:not(.eyebrow) { max-width: 820px; margin: 0 0 8px; color: var(--muted); }
.security-first__copy .text-link { font-weight: 650; }
.insurance-stamp--prominent {
  justify-self: center;
  width: 230px;
}
.security-first--services { margin-top: 5px; margin-bottom: 18px; }

@media (max-width: 760px) {
  .insurance-stamp--banner { top: 6px; right: 2px; width: 168px; }
  .security-first { grid-template-columns: 1fr; gap: 12px; padding: 19px; }
  .insurance-stamp--prominent { width: 196px; }
  .security-first__copy { order: 1; }
}
@media (max-width: 460px) {
  .insurance-stamp--banner { width: 138px; top: 4px; }
}
'''
    (ROOT / "assets" / "css" / "v17.css").write_text(css, encoding="utf-8")


def update_readme() -> None:
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    readme = readme.replace("# Clou & C° — proposition indépendante V16", "# Clou & C° — proposition indépendante V17", 1)
    note = "\n\n## V17 — tampon décennale au premier regard\n\n- Le tampon rouge cliquable est placé dans l’espace blanc immédiatement sous le bandeau supérieur, aligné à droite et avant le titre d’accueil. Son visuel SVG n’affiche que « VOTRE GARANTIE DÉCENNALE », sans année, format de fichier ni consigne d’ouverture. Au survol et au focus clavier, il se soulève et s’agrandit légèrement pour signaler l’action ; le clic ouvre l’attestation annuelle.\n- Sur « Nos services », le même repère est placé sous le titre et avant les étapes de méthode.\n- V17 est créée depuis V16 ; les versions précédentes restent intactes. L’attestation annuelle devra être renouvelée avant publication après sa période de validité.\n"
    heading = "## V17 — tampon décennale au premier regard"
    if heading in readme:
        previous, _ = readme.rsplit(heading, 1)
        readme = previous.rstrip() + "\n\n" + note.strip() + "\n"
    else:
        readme += note
    path.write_text(readme, encoding="utf-8")


def main() -> None:
    if not (ROOT / PDF_HREF).is_file():
        raise FileNotFoundError(f"Insurance certificate not found: {ROOT / PDF_HREF}")
    write_stamp_svg()
    update_home()
    update_services()
    write_stylesheet()
    update_readme()
    print(f"Updated V17 in {ROOT}")


if __name__ == "__main__":
    main()
