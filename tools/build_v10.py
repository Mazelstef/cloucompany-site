"""Build V10: correct French punctuation and improve the method page rhythm."""

import build_v09 as base

ROOT = base.ROOT


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected one {label}; found {count}")
    return text.replace(old, new, 1)


def main():
    base.main()

    page_path = ROOT / "savoir-faire.html"
    page = page_path.read_text(encoding="utf-8")
    page = replace_once(
        page,
        '<header class="page-title page-width">',
        '<header class="page-title page-width method-page-title">',
        "method page title",
    )
    page = replace_once(
        page,
        '<section class="section page-width"><ol class="method-steps">',
        '<section class="section page-width method-steps-section"><ol class="method-steps">',
        "method steps section",
    )
    page = replace_once(page, "ordre : c’est", "ordre&nbsp;: c’est", "French colon spacing")
    page_path.write_text(page, encoding="utf-8")

    css = '''/* V10 — a closer transition from the introduction into the method steps. */
.site-v02 .method-page-title {
  padding-top: clamp(38px, 4.6vw, 58px);
  padding-bottom: clamp(18px, 2.2vw, 28px);
}
.site-v02 .method-steps-section {
  padding-top: 0;
  padding-bottom: clamp(56px, 6vw, 76px);
}
.site-v02 .method-steps { max-width: 980px; }
.site-v02 .method-steps li {
  grid-template-columns: 64px 1fr;
  gap: clamp(16px, 2vw, 22px);
  padding-block: clamp(18px, 2vw, 22px);
}
.site-v02 .method-steps h2 { margin-bottom: 6px; }

@media (max-width: 720px) {
  .site-v02 .method-page-title { padding-top: 34px; padding-bottom: 18px; }
  .site-v02 .method-steps-section { padding-block: 0 48px; }
  .site-v02 .method-steps li {
    grid-template-columns: 42px 1fr;
    gap: 12px;
    padding-block: 17px;
  }
  .site-v02 .method-steps h2 { font-size: 25px; }
}
'''
    css_path = ROOT / "assets" / "css" / "v10.css"
    css_path.write_text(css, encoding="utf-8")

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v10.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v09.css">\n'
    for html_path in ROOT.glob("*.html"):
        html = html_path.read_text(encoding="utf-8")
        if stylesheet_link.strip() not in html:
            if previous_link not in html:
                raise RuntimeError(f"V09 stylesheet reference not found in {html_path.name}")
            html = html.replace(previous_link, previous_link + stylesheet_link, 1)
            html_path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
