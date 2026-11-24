"""Build V08 using Patrick's supplied Clou & Cie logo in all brand-mark positions."""

import build_v07 as base


ROOT = base.ROOT

HEADER_WORDMARK = '<a class="nav-brand" href="index.html" aria-label="Clou &amp; C°, accueil"><span>Clou</span><i>&amp;</i><span>C°</span></a>'
HEADER_LOGO = '<a class="nav-brand nav-brand--image" href="index.html" aria-label="Clou &amp; Cie, accueil"><img src="assets/images/identite/logo-clou-cie.png" alt=""></a>'
FOOTER_WORDMARK = '<a class="nav-brand" href="index.html"><span>Clou</span><i>&amp;</i><span>C°</span></a>'
FOOTER_LOGO = '<a class="nav-brand nav-brand--image" href="index.html" aria-label="Clou &amp; Cie, accueil"><img src="assets/images/identite/logo-clou-cie.png" alt=""></a>'
ABOUT_WORDMARK = '<div class="about-mark"><span>Clou</span><i>&amp;</i><span>C°</span><small>Rénovation · Bordeaux</small></div>'
ABOUT_LOGO = '<div class="about-mark about-mark--image"><img src="assets/images/identite/logo-clou-cie.png" alt="Logo Clou &amp; Cie"><small>Rénovation · Bordeaux</small></div>'


def replace_once(page, original, replacement, page_name, label):
    count = page.count(original)
    if count != 1:
        raise RuntimeError(f"Expected one {label} in {page_name}; found {count}")
    return page.replace(original, replacement, 1)


def main():
    base.main()

    stylesheet_link = '  <link rel="stylesheet" href="assets/css/v08.css">\n'
    previous_link = '  <link rel="stylesheet" href="assets/css/v07.css">\n'
    for page_path in ROOT.glob("*.html"):
        page = page_path.read_text(encoding="utf-8")
        page = replace_once(page, HEADER_WORDMARK, HEADER_LOGO, page_path.name, "header wordmark")
        page = replace_once(page, FOOTER_WORDMARK, FOOTER_LOGO, page_path.name, "footer wordmark")
        if page_path.name == "a-propos.html":
            page = replace_once(page, ABOUT_WORDMARK, ABOUT_LOGO, page_path.name, "about mark")
        if stylesheet_link.strip() not in page:
            if previous_link not in page:
                raise RuntimeError(f"V07 stylesheet reference not found in {page_path.name}")
            page = page.replace(previous_link, previous_link + stylesheet_link, 1)
        page_path.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
