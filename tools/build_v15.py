from __future__ import annotations

import html
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARENT = ROOT.parent
V14 = PARENT / "site-clou-independant V14"
VIDEO_DIR = ROOT / "assets" / "video"
SELECTION = VIDEO_DIR / "selection"
POSTERS = VIDEO_DIR / "posters"

NAV_ITEMS = [
    ("Accueil", "index.html"),
    ("Nos services", "savoir-faire.html"),
    ("Cuisines", "cuisines.html"),
    ("Salles de bains", "salles-de-bains.html"),
    ("Réalisations", "galerie.html"),
    ("De l’envie au chantier", "a-propos.html"),
    ("Contact", "contact.html"),
]
ACTIVE_PAGE = {
    "assurances.html": "savoir-faire.html",
    "videotheque.html": "galerie.html",
    "conception-3d.html": "galerie.html",
}


def rename_if_needed(folder: Path, old: str, new: str) -> None:
    source = folder / old
    target = folder / new
    if target.exists():
        return
    if source.exists():
        source.rename(target)


def prepare_video_assets() -> None:
    rename_if_needed(SELECTION, "proposition-salle-de-bain-3d-rougemont.mp4", "proposition-salle-de-bain-3d.mp4")
    rename_if_needed(POSTERS, "proposition-salle-de-bain-3d-rougemont.jpg", "proposition-salle-de-bain-3d.jpg")
    rename_if_needed(SELECTION, "cuisine-masse.mp4", "cuisine-chantier.mp4")
    rename_if_needed(POSTERS, "cuisine-masse.jpg", "cuisine-chantier.jpg")

    # Make a short, self-contained extract from the V14 copy. Its opening title,
    # which names the clients, is excluded; the V14 source remains untouched.
    source = V14 / "assets" / "video" / "selection" / "salle-de-bain-david-talence.mp4"
    clip = SELECTION / "salle-de-bains-etapes-techniques-60s.mp4"
    poster = POSTERS / "salle-de-bains-etapes-techniques.jpg"
    if not clip.exists():
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg or not source.is_file():
            raise FileNotFoundError("FFmpeg or the V14 bathroom video source is unavailable.")
        subprocess.run([
            ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
            "-ss", "80", "-i", str(source), "-t", "60",
            "-map", "0:v:0", "-map", "0:a?", "-vf", "scale=-2:720",
            "-c:v", "libx264", "-preset", "medium", "-crf", "25",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
            "-movflags", "+faststart", str(clip),
        ], check=True)
    if not poster.exists():
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg or not source.is_file():
            raise FileNotFoundError("FFmpeg or the V14 bathroom video source is unavailable.")
        subprocess.run([
            ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
            "-ss", "80", "-i", str(source), "-frames:v", "1", "-q:v", "2", str(poster),
        ], check=True)

    # Keep the selected public video set small and use neutral filenames.
    for name in (
        "salle-de-bain-david-talence.mp4",
        "etude-volumes-cheze.mp4",
    ):
        (SELECTION / name).unlink(missing_ok=True)
    for name in (
        "salle-de-bain-david-talence.jpg",
        "etude-volumes-cheze.jpg",
    ):
        (POSTERS / name).unlink(missing_ok=True)


def nav_markup(page_name: str, *, banner: bool) -> str:
    active = ACTIVE_PAGE.get(page_name, page_name)
    cls = ' class="masthead__nav" aria-label="Navigation du bandeau"' if banner else ' class="primary-nav" id="primary-nav" aria-label="Navigation principale"'
    anchors = []
    for label, href in NAV_ITEMS:
        current = ' aria-current="page"' if href == active else ""
        if banner:
            anchors.append(f'<a href="{href}" aria-label="{html.escape(label, quote=True)}"{current}>{html.escape(label)}</a>')
        else:
            anchors.append(f'<a href="{href}"{current}>{html.escape(label)}</a>')
    return f"<nav{cls}>" + "".join(anchors) + "</nav>"


def rewrite_common_pages() -> None:
    for path in ROOT.glob("*.html"):
        if path.name == "chantier.html":
            continue
        page = path.read_text(encoding="utf-8")
        page = page.replace("contact.html#demander-un-devis", "contact.html#presenter-mon-projet")
        page = page.replace('id="demander-un-devis"', 'id="presenter-mon-projet"')
        page = page.replace("assets/video/selection/proposition-salle-de-bain-3d-rougemont.mp4", "assets/video/selection/proposition-salle-de-bain-3d.mp4")
        page = page.replace("assets/video/posters/proposition-salle-de-bain-3d-rougemont.jpg", "assets/video/posters/proposition-salle-de-bain-3d.jpg")
        page = page.replace("assets/video/selection/cuisine-masse.mp4", "assets/video/selection/cuisine-chantier.mp4")
        page = page.replace("assets/video/posters/cuisine-masse.jpg", "assets/video/posters/cuisine-chantier.jpg")
        page = page.replace("assets/video/selection/etude-volumes-cheze.mp4", "assets/video/selection/etude-volumes-3d.mp4")
        page = page.replace("assets/video/posters/etude-volumes-cheze.jpg", "assets/video/posters/etude-volumes-3d.jpg")
        page = page.replace("Rougemont · maquette virtuelle de salle de bains", "Proposition de salle de bains en 3D · projet non réalisé")
        page = page.replace("de la proposition de salle de bains Rougemont en 3D", "de la proposition de salle de bains en 3D")
        page = page.replace("Étude de volumes du projet Cheze", "Étude de volumes en 3D")
        page = page.replace("Étude de volumes · Cheze", "Étude de volumes en 3D")
        page = page.replace("Cuisine rénovée, chantier Masse", "Cuisine rénovée, chantier réel")
        page = page.replace("Cuisine · chantier Masse", "Cuisine rénovée · chantier réel")
        page = page.replace("Salle de bains, chantier David à Talence", "Salle de bains en rénovation, chantier réel")
        page = page.replace("Salle de bains · David, Talence", "Salle de bains · extrait de chantier réel")
        page = page.replace("href=" + '"chantier.html"', 'href="a-propos.html#journal-de-chantier"')

        masthead_pattern = re.compile(r'<nav class="masthead__nav"[^>]*>.*?</nav>', re.S)
        page, count = masthead_pattern.subn(nav_markup(path.name, banner=True), page, count=1)
        if count != 1:
            raise RuntimeError(f"Bandeau introuvable dans {path.name}")
        primary_pattern = re.compile(r'<nav class="primary-nav"[^>]*>.*?</nav>', re.S)
        page, count = primary_pattern.subn(nav_markup(path.name, banner=False), page, count=1)
        if count != 1:
            raise RuntimeError(f"Menu mobile introuvable dans {path.name}")
        footer_items = [
            ("Cuisines", "cuisines.html"),
            ("Salles de bains", "salles-de-bains.html"),
            ("Réalisations", "galerie.html"),
            ("Vidéothèque", "videotheque.html"),
            ("Proposition 3D", "conception-3d.html"),
            ("Nos services", "savoir-faire.html"),
            ("De l’envie au chantier", "a-propos.html#journal-de-chantier"),
            ("Assurances", "assurances.html"),
        ]
        footer_nav = '<nav class="footer-discover__links" aria-label="Découvrir">' + "".join(
            f'<a href="{href}">{label}</a>' for label, href in footer_items
        ) + "</nav>"
        page, count = re.subn(r'<nav class="footer-discover__links"[^>]*>.*?</nav>', footer_nav, page, count=1, flags=re.S)
        if count != 1:
            raise RuntimeError(f"Footer discovery navigation not found in {path.name}")
        page = re.sub(r'<a class="nav-cta"[^>]*>.*?</a>', "", page, count=1, flags=re.S)
        if 'assets/css/v15.css' not in page:
            page = page.replace(
                '  <link rel="stylesheet" href="assets/css/v14.css">',
                '  <link rel="stylesheet" href="assets/css/v14.css">\n  <link rel="stylesheet" href="assets/css/v15.css">',
                1,
            )
        if 'assets/css/v15.css' not in page:
            raise RuntimeError(f"V15 stylesheet link not added to {path.name}")
        if path.name == "contact.html":
            page = re.sub(r'<title>.*?</title>', '<title>Contact | Clou &amp; C° Bordeaux</title>', page, count=1, flags=re.S)
            page = page.replace("Contact et demande de devis | Clou &amp; C° Bordeaux", "Contact | Clou &amp; C° Bordeaux")
        path.write_text(page, encoding="utf-8")


def rewrite_about_page() -> None:
    path = ROOT / "a-propos.html"
    page = path.read_text(encoding="utf-8")
    page = re.sub(r'<title>.*?</title>', '<title>De l’envie au chantier | Clou &amp; C° Bordeaux</title>', page, count=1, flags=re.S)
    page = re.sub(r'(<meta name="description" content=")[^"]*(">)', r'\1Du premier échange aux étapes invisibles d’une rénovation : découvrez le journal d’un chantier réel et le travail qui prépare le résultat.\2', page, count=1)
    page = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', r'\1De l’envie au chantier | Clou &amp; C° Bordeaux\2', page, count=1)
    page = re.sub(r'(<meta property="og:description" content=")[^"]*(">)', r'\1Du premier échange aux étapes invisibles d’une rénovation : découvrez le journal d’un chantier réel et le travail qui prépare le résultat.\2', page, count=1)

    main = '''<main id="contenu">
    <header class="page-title page-width journey-page-title"><p class="eyebrow">De l’envie au chantier · Relation directe</p><h1>Un projet se construit dans l’échange.</h1><p class="page-lede">Avant les travaux, nous parlons de votre logement, de vos habitudes, de vos priorités et de l’enveloppe prévue. Le projet se définit avec vous ; les étapes se préparent avant que les finitions rendent une grande partie du travail invisible.</p></header>
    <section class="section page-width flipbook-feature flipbook-feature--journey" id="journal-de-chantier" aria-labelledby="flipbook-heading"><div class="flipbook-feature__heading"><p class="eyebrow">Un journal de chantier réel · 14 pages</p><h2 id="flipbook-heading">Comprendre ce que la pièce terminée ne montre plus.</h2><p>Ce flipbook suit une rénovation de salle de bains, du premier échange aux contrôles finaux. Il donne à voir les préparations, les réseaux, l’étanchéité et les choix à respecter avant les finitions.</p><div class="journey-hours"><strong>150 h sur 180 h</strong><p>Dans l’exemple présenté, près de 150 heures sont consacrées aux préparations et aux étapes techniques qui disparaîtront sous les finitions ; environ 30 heures correspondent au rendu visible. Ces durées décrivent ce chantier précis, pas un forfait standard.</p></div></div><div class="flipbook-viewer"><iframe class="flipbook-viewer__frame" src="https://heyzine.com/flip-book/75f13acf97.html" title="Flipbook : journal d’une rénovation de salle de bains, 14 pages" allowfullscreen="allowfullscreen" allow="clipboard-write; fullscreen" scrolling="no" loading="eager"><p>Le lecteur ne s’affiche pas ? <a href="https://heyzine.com/flip-book/75f13acf97.html" target="_blank" rel="noopener noreferrer">Ouvrir le flipbook dans un nouvel onglet</a>.</p></iframe></div><div class="flipbook-actions"><a class="button button--gold" href="https://heyzine.com/flip-book/75f13acf97.html" target="_blank" rel="noopener noreferrer">Feuilleter le journal en plein écran <span aria-hidden="true">↗</span></a><a class="text-link" href="assets/documents/journal-renovation-salle-de-bains.pdf" download="Journal-renovation-salle-de-bains-Clou-Cie.pdf">Télécharger le journal complet · PDF <span aria-hidden="true">↓</span></a></div><p class="flipbook-feature__note">Ce récit illustre un chantier précis. Les choix techniques et le temps nécessaire varient selon chaque logement.</p></section>
    <section class="section section--soft"><div class="page-width"><div class="about-layout journey-relationship"><div class="about-mark about-mark--image"><span class="brand-lockup brand-lockup--about" role="img" aria-label="Logo Clou &amp; Cie accompagné de Monsieur Clou"><img class="brand-lockup__image" src="assets/images/identite/logo-clou-cie-monsieur-clou.png" alt=""></span><small>Rénovation · Bordeaux &amp; Gironde</small></div><div class="journey-relationship__copy"><p class="eyebrow">Un interlocuteur direct · Depuis 2005</p><h2>Écouter, expliquer, puis avancer ensemble.</h2><p>Je suis Patrick Mazelaygue, artisan à Bordeaux depuis 2005. Le premier échange sert à comprendre ce que vous souhaitez changer, ce qui compte pour votre quotidien et les contraintes de la pièce.</p><p>Nous précisons ensuite le projet, les fournitures et l’ordre des travaux. Je vous explique les choix retenus et les points importants avant le démarrage ; le devis décrit les prestations prévues pour votre chantier.</p><div class="journey-relationship__links"><a class="text-link" href="savoir-faire.html">Découvrir nos services et les étapes d’un chantier <span aria-hidden="true">→</span></a><a class="text-link" href="assurances.html#attestation-consultee">Consulter l’attestation et son périmètre <span aria-hidden="true">→</span></a></div></div></div></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Un projet à étudier ensemble</p><h2>Parlons de la pièce que vous souhaitez transformer.</h2></div><a class="button button--light" href="contact.html#presenter-mon-projet">Contact <span aria-hidden="true">→</span></a></section>
  </main>'''
    page, count = re.subn(r'<main id="contenu">.*?</main>', main, page, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError("Main content section not replaced in a-propos.html")
    path.write_text(page, encoding="utf-8")


def rewrite_services_page() -> None:
    path = ROOT / "savoir-faire.html"
    page = path.read_text(encoding="utf-8")
    old = "Le coût dépend de l’état du logement, de l’étendue des travaux, des équipements et des matériaux choisis. Le devis précise les prestations prévues pour que le projet soit compréhensible avant le démarrage."
    new = "Le devis décrit le projet retenu, les prestations, les équipements et les fournitures nécessaires, en suivant l’ordre prévu des travaux. Le coût dépend de l’état du logement et des choix arrêtés ensemble avant le démarrage."
    page = page.replace(old, new)
    if "method-insurance-proof" not in page:
        marker = '</ol></section>\n    <section class="section section--soft"><div class="page-width split-note">'
        insurance = '''</ol></section>
    <section class="section page-width method-insurance-section"><div class="method-insurance-proof"><div><p class="eyebrow">Une garantie vérifiable</p><h2>Décennale et responsabilité civile professionnelle.</h2><p>Je réalise les travaux relevant de mon activité déclarée dans le cadre de mon assurance décennale et de ma responsabilité civile professionnelle. L’attestation annuelle précise les activités, la période et les limites applicables au projet.</p></div><a class="button button--gold" href="assurances.html#attestation-consultee">Consulter l’attestation <span aria-hidden="true">↗</span></a></div></section>
    <section class="section section--soft"><div class="page-width split-note">'''
        if marker not in page:
            raise RuntimeError("Expected method-step boundary missing in savoir-faire.html")
        page = page.replace(marker, insurance, 1)
    path.write_text(page, encoding="utf-8")


def add_realisation_videos() -> None:
    path = ROOT / "galerie.html"
    page = path.read_text(encoding="utf-8")
    if "v15-video-grid" in page:
        return
    block = '''
    <section class="section section--soft realisation-video-section"><div class="page-width"><div class="section-heading"><p class="eyebrow">Deux façons de montrer un projet</p><h2>Une proposition imaginée en 3D, un chantier réel.</h2><p>La maquette montre une salle de bains conçue mais non réalisée. L’extrait de chantier montre des étapes techniques réellement filmées.</p></div><div class="v15-video-grid"><article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/salle-de-bains-etapes-techniques.jpg" aria-label="Extrait d’une rénovation réelle de salle de bains : préparation, étanchéité et implantation"><source src="assets/video/selection/salle-de-bains-etapes-techniques-60s.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Chantier réel · extrait d’une minute</p><h3>Les étapes qui disparaîtront sous les finitions.</h3><p>Préparer les supports, étancher et organiser la pose : des gestes essentiels que la pièce achevée ne montrera plus.</p></div></article><article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/proposition-salle-de-bain-3d.jpg" aria-label="Visite virtuelle d’une proposition de salle de bains en 3D, projet non réalisé"><source src="assets/video/selection/proposition-salle-de-bain-3d.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Projet virtuel · 1 min 58</p><h3>Visite virtuelle d’une proposition de salle de bains en 3D.</h3><p>Une pièce conçue pour être parcourue avant les travaux. Cette proposition n’a pas été réalisée.</p></div></article></div><p class="v15-video-library-link"><a class="text-link" href="videotheque.html">Voir aussi les autres vidéos <span aria-hidden="true">→</span></a></p></div></section>
'''
    page, count = re.subn(r'(\s*<section class="closing-cta page-width">)', block + r'\1', page, count=1)
    if count != 1:
        raise RuntimeError("Gallery closing CTA not found")
    path.write_text(page, encoding="utf-8")


def rewrite_video_library() -> None:
    path = ROOT / "videotheque.html"
    page = path.read_text(encoding="utf-8")
    page = page.replace('<div class="video-grid">', '<div class="video-grid" id="videos-reelles">', 1)
    bath_pattern = re.compile(r'<article class="video-card">.*?assets/video/selection/salle-de-bain-david-talence\.mp4.*?</article>', re.S)
    bath_card = '''<article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/salle-de-bains-etapes-techniques.jpg" aria-label="Étapes techniques d’une rénovation réelle de salle de bains"><source src="assets/video/selection/salle-de-bains-etapes-techniques-60s.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Chantier réel · extrait 01:00</p><h3>Préparer, étancher, poser.</h3><p>Un extrait d’une rénovation documentée, consacré aux étapes techniques avant les finitions.</p></div></article>'''
    if "salle-de-bains-etapes-techniques-60s.mp4" not in page:
        page, count = bath_pattern.subn(bath_card, page, count=1)
        if count != 1:
            raise RuntimeError("Bathroom video card not found in videotheque.html")
    page = page.replace("Cuisine · 02:19", "Cuisine · chantier réel · 02:19")
    page = page.replace("<h3>Cuisine rénovée · chantier réel</h3>", "<h3>Une cuisine rénovée, du chantier à la pièce équipée.</h3>")
    path.write_text(page, encoding="utf-8")


def rewrite_redirect() -> None:
    path = ROOT / "chantier.html"
    path.write_text('''<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,follow">
  <title>Journal de chantier | Clou &amp; C°</title>
  <link rel="canonical" href="https://www.cloucompany.com/a-propos.html">
  <meta http-equiv="refresh" content="0;url=a-propos.html#journal-de-chantier">
</head>
<body>
  <main><h1>Le journal de chantier</h1><p>Le journal complet se trouve sur la page « De l’envie au chantier ».</p><p><a href="a-propos.html#journal-de-chantier">Ouvrir le flipbook de rénovation</a></p></main>
</body>
</html>
''', encoding="utf-8")


def rewrite_supporting_files() -> None:
    assurance_path = ROOT / "assurances.html"
    assurance = assurance_path.read_text(encoding="utf-8")
    assurance = assurance.replace('<div class="insurance-document-panel">', '<div class="insurance-document-panel" id="attestation-consultee">', 1)
    assurance_path.write_text(assurance, encoding="utf-8")

    video_readme = '''VIDÉOS LOCALES — PROPOSITION V15

Sélection visible dans le prototype :
- selection/proposition-salle-de-bain-3d.mp4 — 1 min 58 ; projet virtuel clairement indiqué comme non réalisé.
- selection/salle-de-bains-etapes-techniques-60s.mp4 — extrait de 60 secondes d’un chantier réel, à partir de la phase de préparation et d’étanchéité ; affiche neutre dans posters/.
- selection/cuisine-chantier.mp4 — 2 min 19 ; vidéo réelle de cuisine, intitulé public sans nom de client.

Les vidéos se lancent à la demande et ne bouclent pas. L’extrait de salle de bains est produit à partir de la copie V14, en écartant l’écran de titre qui nomme les clients. La copie V14 et les originaux fournis restent intacts.
'''
    (VIDEO_DIR / "README.txt").write_text(video_readme, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = readme.replace("# Clou & C° — proposition indépendante V14", "# Clou & C° — proposition indépendante V15", 1)
    readme = readme.replace("Cette version locale poursuit la proposition V13", "Cette version locale poursuit la proposition V14", 1)
    readme = readme.replace("`conception-3d.html` — visite virtuelle Rougemont, explicitement présentée comme proposition non réalisée", "`conception-3d.html` — visite virtuelle d’une proposition non réalisée, clairement distinguée des chantiers")
    readme = readme.replace("`chantier.html` — page centrée sur le flipbook intégré d’une rénovation réelle et l’accès au PDF complet", "`a-propos.html` — page « De l’envie au chantier », avec le flipbook au premier plan ; `chantier.html` renvoie vers ce journal")
    readme = readme.replace("Le lecteur reste intégré au début de `chantier.html`.", "Le lecteur du journal reste intégré près du début du parcours, sur la page « De l’envie au chantier ».")
    readme = readme.replace("La V14 resserre le pied de page en répartissant les liens « Découvrir » sur deux colonnes. Partout où la marque Clou & Cie apparaît sous forme de logo, elle est accompagnée de Monsieur Clou.", "La V14 resserre le pied de page en répartissant les liens « Découvrir » sur deux colonnes. Partout où la marque Clou & Cie apparaît sous forme de logo, elle est accompagnée de Monsieur Clou. La V15 simplifie la navigation, rend les animations et vidéos accessibles, place le journal dans le parcours client-artisan et met l’assurance en évidence dans « Nos services ».")
    readme = readme.replace("Quatre vidéos copiées avec leurs affiches sous `assets/video/selection/` et `assets/video/posters/`. La visite Rougemont est gardée dans son intégralité et présentée comme un projet virtuel non réalisé. Les autres vidéos ne démarrent pas automatiquement.", "Trois vidéos visibles avec des noms publics neutres : le projet virtuel 3D complet, un extrait réel de salle de bains d’une minute, et une rénovation de cuisine. Aucun client n’est nommé dans les légendes. Les originaux et V14 restent intacts.")
    readme = readme.replace("La page `chantier.html` intègre le flipbook Heyzine fourni par Patrick.", "Le flipbook Heyzine est mis en avant sur `a-propos.html`, désormais intitulée « De l’envie au chantier ».")
    readme = readme.replace("Sur ordinateur, huit liens HTML reprennent la place des anciens boutons", "Sur ordinateur, sept liens HTML reprennent la place des anciens boutons")
    readme = readme.replace("`tools/build_v14.py` reconstruit les pages antérieures puis intègre le logo combiné et le pied de page resserré. Les styles propres à cette version sont dans `assets/css/v14.css`.", "`tools/build_v15.py` décrit les changements apportés à la copie de V14 ; les styles propres à V15 sont dans `assets/css/v15.css`. La V15 ne modifie ni V14 ni les originaux.")
    v15_note = "\n\n## V15 — parcours et contenus remis en évidence\n\n- Le bandeau conserve sept choix clairs : Accueil, Nos services, Cuisines, Salles de bains, Réalisations, De l’envie au chantier et Contact. Le bouton « Demander un devis » a été retiré ; les appels au contact décrivent une prise de contact et un formulaire qui prépare un e-mail.\n- « De l’envie au chantier » réunit l’échange client-artisan et le flipbook en 14 pages. Le journal apparaît immédiatement après une introduction courte ; le PDF reste téléchargeable. L’exemple indique 150 heures sur 180 pour les étapes qui deviennent invisibles et précise que ces durées décrivent un chantier particulier.\n- « Nos services » reprend les quatre étapes convenues et donne un accès direct à l’attestation d’assurance, dont le périmètre reste expliqué.\n- « Réalisations » réunit les photos, les trois animations rejouables, la visite 3D (proposition non réalisée) et un extrait réel de salle de bains. Le clip d’une minute commence après l’écran de titre qui nomme les clients. La vidéothèque garde une sélection courte, sans patronymes dans ses légendes.\n- Le script JavaScript a été réécrit pour supprimer les déclarations dupliquées responsables de son arrêt, afin que l’état actif des liens et le lancement/rejeu des GIFs fonctionnent.\n"
    if "## V15 — parcours et contenus remis en évidence" not in readme:
        readme += v15_note
    readme_path.write_text(readme, encoding="utf-8")

    sitemap = ROOT / "sitemap.xml"
    if sitemap.exists():
        xml = sitemap.read_text(encoding="utf-8")
        xml = re.sub(r'\s*<url>\s*<loc>https://www\.cloucompany\.com/chantier\.html</loc>.*?</url>', "", xml, flags=re.S)
        sitemap.write_text(xml, encoding="utf-8")


def write_css() -> None:
    css = '''/* V15 — clear seven-button navigation, visible process, and focused video pairing. */
.masthead .masthead__nav {
  grid-template-columns: 1.05fr 1.16fr 1fr 1.25fr 1.14fr 1.72fr 1fr;
  gap: .42%;
}

@media (max-width: 720px) {
  .nav-inner { grid-template-columns: 1fr auto; }
}

.journey-page-title { padding-block: clamp(30px, 4vw, 48px) 6px; }
.journey-page-title h1 { max-width: 980px; }
.journey-page-title .page-lede { max-width: 920px; }
.site-v02 .flipbook-feature--journey { padding-top: clamp(18px, 2.5vw, 28px); }
.site-v02 .flipbook-feature--journey .flipbook-feature__heading { max-width: 920px; margin-bottom: clamp(18px, 2.4vw, 28px); }
.journey-hours {
  display: grid;
  grid-template-columns: minmax(150px, .32fr) 1fr;
  align-items: center;
  gap: 12px 24px;
  max-width: 840px;
  margin: 19px auto 0;
  padding: 17px 22px;
  border-left: 3px solid var(--gold);
  background: var(--cream);
  text-align: left;
}
.journey-hours strong { color: var(--ink); font: 500 27px/1.1 var(--serif); white-space: nowrap; }
.journey-hours p { margin: 0; color: var(--muted); font-size: 14px; line-height: 1.55; }
.journey-relationship { align-items: center; }
.journey-relationship__copy h2 { max-width: 650px; }
.journey-relationship__links { display: grid; gap: 9px; margin-top: 18px; }
#journal-de-chantier, #attestation-consultee, #videos-reelles { scroll-margin-top: 20px; }

.method-insurance-section { padding-top: 0; }
.method-insurance-proof {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: center;
  gap: 24px 36px;
  padding: clamp(22px, 3.2vw, 38px);
  border-left: 4px solid var(--gold);
  background: var(--cream);
}
.method-insurance-proof .eyebrow, .method-insurance-proof h2, .method-insurance-proof p { margin-top: 0; }
.method-insurance-proof h2 { margin-bottom: 10px; font: 500 clamp(25px, 3vw, 34px)/1.2 var(--serif); }
.method-insurance-proof p:last-child { margin-bottom: 0; color: var(--muted); }
.method-insurance-proof .button { white-space: nowrap; }

.v15-video-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-items: start; }
.v15-video-grid .video-card { height: 100%; }
.v15-video-grid .video-card__body { gap: 7px; }
.v15-video-grid .video-card__body .eyebrow, .v15-video-grid .video-card__body h3, .v15-video-grid .video-card__body p { margin-top: 0; }
.v15-video-library-link { margin: 21px 0 0; }

@media (max-width: 760px) {
  .journey-hours { grid-template-columns: 1fr; gap: 7px; }
  .journey-hours strong { font-size: 24px; }
  .method-insurance-proof { grid-template-columns: 1fr; align-items: start; }
  .method-insurance-proof .button { justify-self: start; white-space: normal; }
  .v15-video-grid { grid-template-columns: 1fr; gap: 18px; }
}
'''
    (ROOT / "assets" / "css" / "v15.css").write_text(css, encoding="utf-8")


def write_javascript() -> None:
    js = '''document.addEventListener("DOMContentLoaded", () => {
  document.body.classList.add("js-ready");

  const currentPath = new URL(window.location.href).pathname;
  const currentFile = currentPath.split("/").pop() || "index.html";
  const pageFor = {
    "assurances.html": "savoir-faire.html",
    "videotheque.html": "galerie.html",
    "conception-3d.html": "galerie.html",
    "chantier.html": "a-propos.html"
  };
  const activeFile = pageFor[currentFile] || currentFile;
  document.querySelectorAll(".masthead__nav a[href], .primary-nav a[href]").forEach((link) => {
    link.removeAttribute("aria-current");
    const target = new URL(link.getAttribute("href"), window.location.href);
    if (target.pathname.split("/").pop() === activeFile) {
      link.setAttribute("aria-current", "page");
    }
  });

  const menuButton = document.querySelector(".menu-toggle");
  const primaryNav = document.querySelector("#primary-nav");
  if (menuButton && primaryNav) {
    menuButton.addEventListener("click", () => {
      const isOpen = menuButton.getAttribute("aria-expanded") === "true";
      menuButton.setAttribute("aria-expanded", String(!isOpen));
      primaryNav.classList.toggle("is-open", !isOpen);
    });
    primaryNav.addEventListener("click", (event) => {
      if (event.target.closest("a")) {
        menuButton.setAttribute("aria-expanded", "false");
        primaryNav.classList.remove("is-open");
      }
    });
  }

  document.querySelectorAll("[data-year]").forEach((element) => {
    element.textContent = String(new Date().getFullYear());
  });

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-progress-card]").forEach((card) => {
    const image = card.querySelector("[data-progress-image]");
    const replayButton = card.querySelector("[data-progress-play]");
    const imageButton = card.querySelector("[data-progress-image-play]");
    if (!image || !replayButton || !imageButton) return;

    const poster = image.dataset.poster;
    const animation = image.dataset.gif;
    const setLabel = (label) => {
      replayButton.textContent = label;
      replayButton.setAttribute("aria-label", `${label} de cette salle de bains`);
      imageButton.setAttribute("aria-label", `${label} de cette salle de bains`);
    };
    const play = (replay = false) => {
      image.src = replay ? `${animation}?replay=${Date.now()}` : animation;
      setLabel("Revoir l’évolution");
    };

    replayButton.hidden = false;
    if (reduceMotion) {
      image.src = poster;
      setLabel("Lire l’évolution");
    } else {
      play();
    }
    replayButton.addEventListener("click", () => play(true));
    imageButton.addEventListener("click", () => play(true));
  });

  const contactForm = document.querySelector("[data-contact-form]");
  if (contactForm) {
    contactForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const values = new FormData(contactForm);
      const recipient = contactForm.dataset.email;
      const subject = `Projet de rénovation — ${values.get("project")}`;
      const body = [
        `Nom : ${values.get("name")}`,
        `E-mail : ${values.get("email")}`,
        `Projet : ${values.get("project")}`,
        "",
        String(values.get("message") || "")
      ].join("\\n");
      const mailto = `mailto:${recipient}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      const note = document.querySelector("[data-form-note]");
      if (note) note.textContent = "Votre messagerie va s’ouvrir avec le message prérempli.";
      window.location.href = mailto;
    });
  }
});
'''
    (ROOT / "assets" / "js" / "site.js").write_text(js, encoding="utf-8")


def main() -> None:
    if not V14.is_dir():
        raise FileNotFoundError(f"V14 source folder not found: {V14}")
    prepare_video_assets()
    rewrite_common_pages()
    rewrite_about_page()
    rewrite_services_page()
    add_realisation_videos()
    rewrite_video_library()
    rewrite_redirect()
    rewrite_supporting_files()
    write_css()
    write_javascript()
    print(f"Built V15 in {ROOT}")


if __name__ == "__main__":
    main()
