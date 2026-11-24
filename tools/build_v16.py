from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PDF_HREF = "assets/documents/attestation-assurance-2026.pdf"


def stamp(css_class: str) -> str:
    return f'''<a class="insurance-stamp {css_class}" href="{PDF_HREF}" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir l’attestation d’assurance décennale 2026 au format PDF">
          <span class="insurance-stamp__top">Attestation</span>
          <strong class="insurance-stamp__title">Décennale</strong>
          <span class="insurance-stamp__year">2026 · PDF</span>
          <span class="insurance-stamp__action">Ouvrir le document <span aria-hidden="true">↗</span></span>
        </a>'''


def add_stylesheet(page: str) -> str:
    if 'href="assets/css/v16.css"' in page:
        return page
    marker = '  <link rel="stylesheet" href="assets/css/v15.css">'
    if marker not in page:
        raise RuntimeError("V15 stylesheet reference not found")
    return page.replace(marker, marker + '\n  <link rel="stylesheet" href="assets/css/v16.css">', 1)


def update_home() -> None:
    path = ROOT / "index.html"
    page = path.read_text(encoding="utf-8")
    page = add_stylesheet(page)
    if "insurance-stamp--hero" not in page:
        pattern = re.compile(r'<p class="hero__signature">.*?</p>')
        replacement = '<div class="hero__trust"><p class="hero__signature">Un interlocuteur pour un projet clair, préparé et expliqué.</p>' + stamp("insurance-stamp--hero") + '</div>'
        page, count = pattern.subn(replacement, page, count=1)
        if count != 1:
            raise RuntimeError("Home hero signature not found")
    path.write_text(page, encoding="utf-8")


def update_services() -> None:
    path = ROOT / "savoir-faire.html"
    page = path.read_text(encoding="utf-8")
    page = add_stylesheet(page)
    page = page.replace("Une garantie vérifiable", "La confiance se vérifie avant le chantier")
    page = page.replace("<h2>Décennale et responsabilité civile professionnelle.</h2>", "<h2>Assurance décennale et responsabilité civile professionnelle.</h2>")
    page = page.replace(
        "Je réalise les travaux relevant de mon activité déclarée dans le cadre de mon assurance décennale et de ma responsabilité civile professionnelle. L’attestation annuelle précise les activités, la période et les limites applicables au projet.",
        "Avant de confier les travaux, consultez l’attestation annuelle. Elle précise les activités déclarées, la période de validité et les limites de l’assurance, pour vérifier le périmètre correspondant à votre projet."
    )
    page = page.replace("Voir les garanties <span aria-hidden=\"true\">→</span>", "Voir le périmètre des assurances <span aria-hidden=\"true\">→</span>")
    if "insurance-stamp" not in page:
        old = '<a class="button button--gold" href="assurances.html#attestation-consultee">Consulter l’attestation <span aria-hidden="true">↗</span></a>'
        if old not in page:
            raise RuntimeError("Service insurance link not found")
        page = page.replace(old, stamp("insurance-stamp--services"), 1)
    path.write_text(page, encoding="utf-8")


def write_stylesheet() -> None:
    css = '''/* V16 — prominent, clickable proof of décennale insurance. */
.hero__trust {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 22px;
  margin-top: 18px;
}
.hero__trust .hero__signature { max-width: 310px; margin: 0; }

.insurance-stamp {
  box-sizing: border-box;
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 5px;
  width: 194px;
  aspect-ratio: 1;
  padding: 16px;
  flex: 0 0 auto;
  border: 3px solid #a62f32;
  border-radius: 50%;
  box-shadow: inset 0 0 0 5px #fffaf7, inset 0 0 0 7px #a62f32, 0 12px 25px #6f2b2b1a;
  background: #fffaf7;
  color: #98282c;
  text-align: center;
  text-decoration: none;
  transform: rotate(-6deg);
  transition: transform .18s ease, box-shadow .18s ease, background-color .18s ease;
}
.insurance-stamp:hover { transform: rotate(-2deg) scale(1.035); box-shadow: inset 0 0 0 5px #fffaf7, inset 0 0 0 7px #98282c, 0 15px 29px #6f2b2b2b; background: #fff5f1; }
.insurance-stamp:focus-visible { outline: 3px solid #292a28; outline-offset: 5px; }
.insurance-stamp__top { font-size: 10px; font-weight: 800; letter-spacing: .19em; text-transform: uppercase; }
.insurance-stamp__title { font: 800 22px/1.05 var(--sans, Arial, sans-serif); letter-spacing: .035em; text-transform: uppercase; }
.insurance-stamp__year { font-size: 12px; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
.insurance-stamp__action { margin-top: 2px; font-size: 10px; font-weight: 650; letter-spacing: .02em; }
.insurance-stamp__action span { font-size: 13px; }
.insurance-stamp--hero { width: 150px; }
.insurance-stamp--hero .insurance-stamp__title { font-size: 18px; }
.insurance-stamp--services { justify-self: center; }
.method-insurance-proof { grid-template-columns: minmax(0, 1fr) 210px; }

@media (max-width: 760px) {
  .method-insurance-proof { grid-template-columns: 1fr; }
  .method-insurance-proof .insurance-stamp { justify-self: center; }
}
@media (max-width: 460px) {
  .hero__trust { align-items: flex-start; gap: 14px; }
  .insurance-stamp--hero { width: 132px; padding: 12px; }
  .insurance-stamp--hero .insurance-stamp__title { font-size: 16px; }
  .insurance-stamp--hero .insurance-stamp__top { font-size: 9px; }
  .insurance-stamp--hero .insurance-stamp__year, .insurance-stamp--hero .insurance-stamp__action { font-size: 9px; }
}
@media (max-width: 360px) {
  .hero__trust { flex-direction: column; align-items: flex-start; }
}
@media (prefers-reduced-motion: reduce) {
  .insurance-stamp { transition: none; }
}
'''
    (ROOT / "assets" / "css" / "v16.css").write_text(css, encoding="utf-8")


def update_readme() -> None:
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    readme = readme.replace("# Clou & C° — proposition indépendante V15", "# Clou & C° — proposition indépendante V16", 1)
    note = "\n\n## V16 — décennale rendue visible\n\n- Ajout d’un tampon rouge circulaire « Décennale » sur l’accueil et dans « Nos services ». Chaque tampon ouvre directement l’attestation 2026 en PDF dans un nouvel onglet.\n- Le texte invite à vérifier les activités déclarées, la période de validité et les limites de l’assurance. Les formulations restent liées au document consulté et n’affirment pas que la décennale couvre tout défaut ou tout chantier.\n- V16 est créée depuis la copie V15 ; les versions antérieures et les originaux restent intacts. Avant publication après le 31 décembre 2026, remplacer l’attestation annuelle et son lien.\n"
    if "## V16 — décennale rendue visible" not in readme:
        readme += note
    path.write_text(readme, encoding="utf-8")


def main() -> None:
    pdf = ROOT / PDF_HREF
    if not pdf.is_file():
        raise FileNotFoundError(f"Insurance certificate not found: {pdf}")
    update_home()
    update_services()
    write_stylesheet()
    update_readme()
    print(f"Updated V16 in {ROOT}")


if __name__ == "__main__":
    main()
