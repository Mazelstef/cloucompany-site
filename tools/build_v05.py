from pathlib import Path
from html import escape
import re


ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://www.cloucompany.com"


DESKTOP_LINKS = [
    ("Accueil", "index.html"),
    ("Nos services", "savoir-faire.html"),
    ("Cuisines", "cuisines.html"),
    ("Salles de bains", "salles-de-bains.html"),
    ("Réalisations", "galerie.html"),
    ("À propos", "a-propos.html"),
    ("Contact", "contact.html"),
    ("Demander un devis", "contact.html#demander-un-devis"),
]

MOBILE_LINKS = [
    ("Accueil", "index.html", "home"),
    ("Cuisines", "cuisines.html", "kitchens"),
    ("Salles de bains", "salles-de-bains.html", "bathrooms"),
    ("Réalisations", "galerie.html", "projects"),
    ("Vidéothèque", "videotheque.html", "videos"),
    ("Projet 3D", "conception-3d.html", "concept"),
    ("Savoir-faire", "savoir-faire.html", "method"),
    ("Assurances", "assurances.html", "insurance"),
    ("À propos", "a-propos.html", "about"),
    ("Contact", "contact.html", "contact"),
]


def header(current):
    image_nav = "".join(
        f'<a href="{href}" aria-label="{escape(label)}"></a>'
        for label, href in DESKTOP_LINKS
    )
    mobile_nav = "".join(
        f'<a href="{href}"{aria_current}>{label}</a>'
        for label, href, key in MOBILE_LINKS
        for aria_current in [' aria-current="page"' if key == current else ""]
    )
    return f'''<a class="skip-link" href="#contenu">Aller au contenu</a>
  <header class="site-header">
    <div class="masthead">
      <div class="masthead__visual">
        <nav class="masthead__nav" aria-label="Navigation du bandeau">{image_nav}</nav>
        <img class="masthead__still" src="assets/images/bandeau-superieur-v15.png" alt="Clou &amp; C° : rénovation de cuisines et de salles de bains à Bordeaux" fetchpriority="high">
      </div>
      <div class="masthead__caption"><span>Rénovation de cuisines &amp; salles de bains · Bordeaux &amp; Gironde</span></div>
    </div>
    <div class="nav-wrap"><div class="nav-inner">
      <a class="nav-brand" href="index.html" aria-label="Clou &amp; C°, accueil"><span>Clou</span><i>&amp;</i><span>C°</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav"><span class="menu-toggle__lines" aria-hidden="true"></span><span class="menu-toggle__label">Menu</span></button>
      <nav class="primary-nav" id="primary-nav" aria-label="Navigation principale">{mobile_nav}</nav>
      <a class="nav-cta" href="contact.html#demander-un-devis">Parlons de votre projet <span aria-hidden="true">↗</span></a>
    </div></div>
  </header>'''


def footer():
    return '''<footer class="site-footer">
    <div class="page-width footer-top">
      <div class="footer-brand"><a class="nav-brand" href="index.html"><span>Clou</span><i>&amp;</i><span>C°</span></a><p>Rénovation de cuisines &amp; salles de bains<br>Bordeaux · Gironde</p></div>
      <div><h2>Découvrir</h2><a href="cuisines.html">Cuisines</a><a href="salles-de-bains.html">Salles de bains</a><a href="galerie.html">Réalisations</a><a href="videotheque.html">Vidéothèque</a><a href="conception-3d.html">Proposition 3D</a><a href="savoir-faire.html">Savoir-faire</a><a href="assurances.html">Assurances</a></div>
      <div><h2>Parlons de votre projet</h2><a href="tel:+33631909535">06 31 90 95 35</a><a href="mailto:clou-cie@hotmail.fr">clou-cie@hotmail.fr</a><span>85, rue de Lacanau<br>33200 Bordeaux</span></div>
    </div>
    <div class="page-width footer-bottom"><span>© <span data-year>2026</span> Clou &amp; C°</span><div><a href="mentions-legales.html">Mentions légales</a><a href="politique-cookies.html">Cookies</a><a href="politique-confidentialite.html">Confidentialité</a><a href="conditions-utilisation.html">Conditions d’utilisation</a></div></div>
  </footer>'''


def document(filename, title, description, current, main, schema=False):
    canonical = BASE_URL + ("/" if filename == "index.html" else f"/{filename}")
    schema_block = '''<script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "name": "Clou & C°",
    "url": "https://www.cloucompany.com/",
    "description": "Rénovation de cuisines et de salles de bains à Bordeaux et en Gironde.",
    "foundingDate": "2005",
    "areaServed": ["Bordeaux", "Gironde"],
    "telephone": "+33631909535",
    "email": "clou-cie@hotmail.fr",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "85 rue de Lacanau",
      "postalCode": "33200",
      "addressLocality": "Bordeaux",
      "addressCountry": "FR"
    }
  }
  </script>''' if schema else ""
    if main.lstrip().startswith("<main"):
        main_block = main
    else:
        main_block = f'<main id="contenu">{main}</main>'
    return f'''<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f7f5ef">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{canonical}">
  <link rel="stylesheet" href="assets/css/site.css">
  <link rel="stylesheet" href="assets/css/v02.css">
  <link rel="stylesheet" href="assets/css/v03.css">
  <link rel="stylesheet" href="assets/css/v04.css">
  <link rel="stylesheet" href="assets/css/v05.css">
  {schema_block}
</head>
<body data-page="{current}" class="site-v02">
  {header(current)}
  {main_block}
  {footer()}
  <script src="assets/js/site.js" defer></script>
</body>
</html>
'''


PAGES = {
    "index.html": (
        "Rénovation de cuisine et salle de bains à Bordeaux | Clou & C°",
        "Un artisan à Bordeaux et en Gironde pour rénover cuisines et salles de bains, du premier échange aux finitions.",
        "home",
        '''<section class="hero page-width">
      <div class="hero__copy"><p class="eyebrow">Artisan · Bordeaux &amp; Gironde · Depuis 2005</p>
        <h1>Rénover une cuisine ou une salle de bains, à votre mesure.</h1>
        <p class="hero__lead">Clou &amp; C° accompagne les projets de rénovation du premier échange aux finitions, avec une attention portée à la pièce, aux usages et au budget prévu. Pour les travaux relevant des activités déclarées, l’entreprise s’appuie sur <a class="hero-insurance-link" href="assurances.html">une assurance décennale et une assurance de responsabilité civile professionnelle</a>.</p>
        <div class="hero__actions"><a class="button button--gold" href="contact.html#demander-un-devis">Parler de mon projet <span aria-hidden="true">→</span></a><a class="text-link" href="galerie.html">Voir les réalisations <span aria-hidden="true">↗</span></a></div>
        <p class="hero__signature">Un interlocuteur pour un projet clair, préparé et expliqué.</p>
      </div>
      <figure class="hero__figure"><img src="assets/images/projets/cuisine-ilot-clair.webp" alt="Cuisine claire rénovée avec îlot central et rangements intégrés" fetchpriority="high"><figcaption><span>Une réalisation</span><strong>Cuisine claire avec îlot</strong></figcaption></figure>
    </section>
    <section class="proof-strip"><div class="page-width proof-strip__inner"><div><strong>Depuis 2005</strong><span>à Bordeaux et en Gironde</span></div><div><strong>Deux spécialités</strong><span>cuisines &amp; salles de bains</span></div><div><strong>Un projet complet</strong><span>du cadrage aux finitions</span></div><div><strong>Assurances professionnelles</strong><span><a class="trust-link" href="assurances.html">RC Pro &amp; décennale <b aria-hidden="true">→</b></a></span></div></div></section>
    <section class="section page-width" aria-labelledby="home-services"><div class="section-heading"><p class="eyebrow">Deux pièces essentielles</p><h2 id="home-services">Des espaces pensés pour votre quotidien.</h2><p>Le point de départ, c’est la pièce existante : ses dimensions, ses contraintes et la façon dont vous l’utilisez.</p></div>
      <div class="service-tiles">
        <a class="service-tile" href="cuisines.html"><img src="assets/images/projets/cuisine-ilot-retour-bois.webp" alt="Îlot de cuisine avec plan contrasté et retour bois" loading="lazy"><span class="service-tile__body"><span class="eyebrow">Cuisine</span><strong>Implantation, façades et rangements.</strong><span>Découvrir la rénovation de cuisines <b aria-hidden="true">→</b></span></span></a>
        <a class="service-tile" href="salles-de-bains.html"><img src="assets/images/projets/salle-de-bain-double-vasque-beige.webp" alt="Double vasque sur meuble clair avec parement beige texturé" loading="lazy"><span class="service-tile__body"><span class="eyebrow">Salle de bains</span><strong>Confort, circulation et détails techniques.</strong><span>Découvrir la rénovation de salles de bains <b aria-hidden="true">→</b></span></span></a>
      </div>
    </section>
    <section class="budget-band"><div class="page-width budget-band__inner"><p class="eyebrow">Une proposition réaliste</p><h2>Le projet se construit avec vos priorités et l’enveloppe prévue.</h2><p>Les matériaux, les équipements et l’étendue des travaux changent d’un logement à l’autre. Un échange puis un devis détaillé permettent de comprendre ce qui est inclus et les choix qui restent possibles.</p><a class="text-link" href="savoir-faire.html">Voir les étapes d’un projet <span aria-hidden="true">→</span></a></div></section>
    <section class="section page-width"><div class="section-heading section-heading--row"><div><p class="eyebrow">Du réel au projet</p><h2>Des réalisations et une proposition en 3D.</h2></div><a class="text-link" href="galerie.html">Parcourir les réalisations <span aria-hidden="true">→</span></a></div>
      <div class="project-preview">
        <a class="preview-card" href="galerie.html#cuisines"><img src="assets/images/projets/cuisine-ilot-clair.webp" alt="Cuisine avec îlot central" loading="lazy"><span><small>Cuisine</small><strong>Un îlot au centre de la pièce</strong></span></a>
        <a class="preview-card" href="galerie.html#salles-de-bain"><img src="assets/images/projets/salle-de-bain-meuble-vasque-douche.jpg" alt="Salle de bains claire équipée avec douche vitrée et meuble vasque" loading="lazy"><span><small>Salle de bains</small><strong>Une ambiance claire et chaleureuse</strong></span></a>
        <a class="preview-card preview-card--concept" href="conception-3d.html"><img src="assets/video/posters/proposition-salle-de-bain-3d-rougemont.jpg" alt="Vue de la douche dans une proposition de salle de bains modélisée en 3D" loading="lazy"><span><small>Conception 3D · proposition non réalisée</small><strong>Visiter un projet avant sa réalisation</strong></span></a>
      </div>
    </section>
    <section class="method-band"><div class="page-width method-band__inner"><div><p class="eyebrow">Une méthode lisible</p><h2>Comprendre. Préparer. Réaliser.</h2><p>Les choix se posent au fil du projet : besoins, contraintes techniques, ordre des travaux et finitions.</p></div><ol class="steps-compact"><li><span>01</span><div><strong>Échanger</strong><p>Clarifier les usages, les envies et l’enveloppe.</p></div></li><li><span>02</span><div><strong>Préparer</strong><p>Définir le périmètre des travaux et le devis.</p></div></li><li><span>03</span><div><strong>Réaliser</strong><p>Suivre les étapes jusqu’aux dernières vues disponibles.</p></div></li></ol></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Votre projet commence par un échange</p><h2>Vous avez une cuisine ou une salle de bains à transformer ?</h2></div><a class="button button--light" href="contact.html">Parlons-en <span aria-hidden="true">→</span></a></section>'''
    ),
    "cuisines.html": (
        "Rénovation de cuisine à Bordeaux | Clou & C°",
        "Conception et rénovation de cuisines à Bordeaux et en Gironde : implantation, rangements, façades, équipements et finitions.",
        "kitchens",
        '''<section class="page-hero page-width"><div><p class="eyebrow">Cuisines · Bordeaux &amp; Gironde</p><h1>Une cuisine qui trouve sa place dans votre quotidien.</h1><p class="page-lede">La circulation, les rangements, les équipements et les finitions se réfléchissent ensemble, à partir de votre pièce et de vos habitudes.</p><div class="hero__actions"><a class="button button--gold" href="contact.html#demander-un-devis">Parler de ma cuisine <span aria-hidden="true">→</span></a><a class="text-link" href="galerie.html#cuisines">Voir des exemples <span aria-hidden="true">↗</span></a></div></div><figure class="page-hero__figure"><img src="assets/images/projets/cuisine-ilot-retour-bois.webp" alt="Îlot de cuisine avec plan foncé et retour en bois" fetchpriority="high"><figcaption>Une implantation avec îlot et retour bois</figcaption></figure></section>
    <section class="section page-width"><div class="section-heading"><p class="eyebrow">Des choix qui se répondent</p><h2>Implantation, façades, surfaces et équipements.</h2><p>Un détail isolé ne suffit pas à faire une cuisine fonctionnelle. L’ensemble doit correspondre à la pièce et à la façon dont vous y vivez.</p></div><div class="detail-grid"><article><span>01</span><h3>La circulation</h3><p>Accès aux rangements, zones de préparation, ouvertures et place disponible autour de l’îlot ou de la table.</p></article><article><span>02</span><h3>Les façades et les plans</h3><p>Laque, finitions mates ou effets bois : les matériaux se choisissent selon l’usage, la lumière et l’entretien souhaité.</p></article><article><span>03</span><h3>Les raccordements</h3><p>Équipements, réseaux et finitions se coordonnent dans le périmètre précis du chantier.</p></article></div></section>
    <section class="section section--soft"><div class="page-width"><div class="section-heading section-heading--row"><div><p class="eyebrow">Images de chantiers</p><h2>Deux cuisines, deux configurations.</h2></div><a class="text-link" href="galerie.html#cuisines">Voir la galerie <span aria-hidden="true">→</span></a></div><div class="photo-grid photo-grid--two"><figure class="photo-card"><img src="assets/images/projets/cuisine-ilot-clair.webp" alt="Cuisine claire avec îlot central et façades lisses" loading="lazy"><figcaption><span>Cuisine · îlot central</span><small>Façades claires, rangements intégrés et plan de travail.</small></figcaption></figure><figure class="photo-card"><img src="assets/images/projets/cuisine-ilot-retour-bois.webp" alt="Cuisine avec îlot, plan contrasté et tablette de repas en bois" loading="lazy"><figcaption><span>Cuisine · îlot et retour bois</span><small>Un espace de préparation prolongé par un coin repas.</small></figcaption></figure></div></div></section>
    <section class="section page-width"><div class="split-note"><div><p class="eyebrow">Avant de choisir une finition</p><h2>Faire des choix cohérents avec la pièce.</h2></div><div><p>Une façade brillante, un plan plus sombre ou un détail bois changent la perception de l’espace. Le projet sert à comparer ces options dans leur contexte, avec les contraintes de rangement, d’entretien et de budget.</p><a class="text-link" href="savoir-faire.html">Comment se déroule le projet <span aria-hidden="true">→</span></a></div></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Cuisine</p><h2>Parlons de la pièce, des usages et de votre enveloppe.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Présenter mon projet <span aria-hidden="true">→</span></a></section>'''
    ),
    "salles-de-bains.html": (
        "Rénovation de salle de bains à Bordeaux | Clou & C°",
        "Rénovation de salles de bains à Bordeaux et en Gironde : revêtements, douche, meuble vasque, réseaux et finitions.",
        "bathrooms",
        '''<section class="page-hero page-width"><div><p class="eyebrow">Salles de bains · Bordeaux &amp; Gironde</p><h1>Une salle de bains pensée jusque dans les détails.</h1><p class="page-lede">L’agencement, les revêtements, les réseaux et les équipements se préparent comme un seul projet, selon l’espace et l’enveloppe disponible.</p><div class="hero__actions"><a class="button button--gold" href="contact.html#demander-un-devis">Parler de ma salle de bains <span aria-hidden="true">→</span></a><a class="text-link" href="galerie.html#salles-de-bain-en-etapes">Voir les étapes en images <span aria-hidden="true">↗</span></a></div></div><figure class="page-hero__figure"><img src="assets/images/projets/salle-de-bain-double-vasque-beige.webp" alt="Double vasque sur meuble clair et parement beige texturé" fetchpriority="high"><figcaption>Double vasque · parement texturé</figcaption></figure></section>
    <section class="section page-width"><div class="split-note"><div><p class="eyebrow">Matières et usages</p><h2>Des textures minérales et des tons chauds.</h2></div><div><p>Travertin ou terrazzo en revêtement mural, grès cérame beige ou imitation chêne au sol : ces pistes se discutent selon la pièce, l’entretien souhaité et le budget. Le rendu final dépend aussi de la lumière, des joints et des équipements.</p><p>Les légendes des photos restent descriptives lorsque la matière réellement posée n’a pas été confirmée.</p></div></div></section>
    <section class="section section--soft"><div class="page-width"><div class="section-heading"><p class="eyebrow">Des réalisations en images</p><h2>Chaque pièce a sa propre configuration.</h2><p>Les photos sélectionnées montrent des équipements et des ambiances différents, sans prétendre représenter une formule unique.</p></div><div class="photo-grid photo-grid--two"><figure class="photo-card"><img src="assets/images/projets/salle-de-bain-double-vasque-beige.webp" alt="Double vasque et parement beige texturé" loading="lazy"><figcaption><span>Double vasque</span><small>Parement beige texturé et plan foncé.</small></figcaption></figure><figure class="photo-card"><img class="image--portrait" src="assets/images/projets/salle-de-bain-douche-sol-bois.webp" alt="Douche vitrée, meuble vasque et sol à effet bois" loading="lazy"><figcaption><span>Douche et sol à effet bois</span><small>Une salle de bains claire avec revêtement au ton bois.</small></figcaption></figure></div></div></section>
    <section class="section page-width"><div class="callout-card"><div><p class="eyebrow">Les chantiers, étape après étape</p><h2>Voir les transformations réellement photographiées.</h2><p>Les séquences montrent les photos disponibles d’une même pièce. Elles s’arrêtent à l’état le plus abouti documenté pour chaque chantier.</p></div><a class="button button--gold" href="galerie.html#salles-de-bain-en-etapes">Voir les trois séquences <span aria-hidden="true">→</span></a></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Salle de bains</p><h2>Définissons ensemble les travaux et les choix utiles.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Présenter mon projet <span aria-hidden="true">→</span></a></section>'''
    ),
    "galerie.html": (
        "Réalisations de cuisines et salles de bains | Clou & C°",
        "Photos de cuisines et salles de bains et séquences de chantier à Bordeaux et en Gironde, fondées sur les images réellement disponibles.",
        "projects",
        '''<header class="page-title page-width"><p class="eyebrow">Réalisations · Photos de chantier</p><h1>Des projets réels, montrés avec leurs étapes.</h1><p class="page-lede">Les images montrent les pièces et les moments effectivement photographiés. Certaines séries s’arrêtent avant une finition parfaite : elles ne sont pas présentées comme des photos de catalogue.</p></header>
    <section class="section page-width" id="cuisines"><div class="section-heading section-heading--row"><div><p class="eyebrow">Cuisines</p><h2>Implantations et détails.</h2></div><a class="text-link" href="cuisines.html">Découvrir les cuisines <span aria-hidden="true">→</span></a></div><div class="photo-grid photo-grid--two"><figure class="photo-card"><img src="assets/images/projets/cuisine-ilot-clair.webp" alt="Cuisine claire avec îlot central" loading="lazy"><figcaption><span>Îlot central</span><small>Façades claires et rangements intégrés.</small></figcaption></figure><figure class="photo-card"><img src="assets/images/projets/cuisine-ilot-retour-bois.webp" alt="Îlot de cuisine avec plan contrasté et retour bois" loading="lazy"><figcaption><span>Îlot et retour bois</span><small>Plan foncé et tablette attenante en bois.</small></figcaption></figure></div></section>
    <section class="section section--soft" id="salles-de-bain"><div class="page-width"><div class="section-heading section-heading--row"><div><p class="eyebrow">Salles de bains</p><h2>Équipements et revêtements.</h2></div><a class="text-link" href="salles-de-bains.html">Découvrir les salles de bains <span aria-hidden="true">→</span></a></div><div class="photo-grid photo-grid--three"><figure class="photo-card"><img src="assets/images/projets/salle-de-bain-double-vasque-beige.webp" alt="Double vasque avec parement beige texturé" loading="lazy"><figcaption><span>Double vasque</span><small>Parement texturé et plan foncé.</small></figcaption></figure><figure class="photo-card"><img class="image--portrait" src="assets/images/projets/salle-de-bain-douche-sol-bois.webp" alt="Douche vitrée et sol à effet bois" loading="lazy"><figcaption><span>Douche et sol à effet bois</span><small>Vue générale de la pièce équipée.</small></figcaption></figure><figure class="photo-card"><img src="assets/images/projets/salle-de-bain-meuble-vasque-douche.jpg" alt="Salle de bains équipée avec douche vitrée et meuble vasque" loading="lazy"><figcaption><span>Meuble vasque et douche</span><small>Une vue de la pièce après équipement.</small></figcaption></figure></div></div></section>
    <section class="section page-width progression-section" id="salles-de-bain-en-etapes"><div class="section-heading"><p class="eyebrow">Trois rénovations en images</p><h2>Suivre l’évolution sans reconstituer ce qui manque.</h2><p>Chaque animation rassemble des photos réelles d’un même chantier. Elle se joue une fois, puis s’arrête sur la dernière image disponible ; cliquez dessus pour revoir la séquence.</p></div><div class="progression-grid">
      <article class="progression-card" data-progress-card><div class="progression-media"><button class="progression-image-button" type="button" data-progress-image-play aria-label="Rejouer l’évolution de cette salle de bains"><img src="assets/images/progression/progression-sdb-01-poster.jpg" data-poster="assets/images/progression/progression-sdb-01-poster.jpg" data-gif="assets/images/progression/progression-sdb-01.gif" data-progress-image width="480" height="360" loading="eager" alt="Salle de bains, progression des travaux jusqu’à la douche équipée"></button></div><div class="progression-card__body"><p class="eyebrow">Préparation et pièce équipée</p><h3>De la préparation à la pièce équipée.</h3><p>Les photos suivent les étapes de cette salle de bains jusqu’à la douche et au meuble vasque.</p><button class="progression-replay" type="button" data-progress-play hidden>Lire l’évolution</button></div></article>
      <article class="progression-card" data-progress-card><div class="progression-media"><button class="progression-image-button" type="button" data-progress-image-play aria-label="Rejouer l’évolution de la salle de bains à Pessac"><img src="assets/images/progression/progression-sdb-02-poster.jpg" data-poster="assets/images/progression/progression-sdb-02-poster.jpg" data-gif="assets/images/progression/progression-sdb-02.gif" data-progress-image width="480" height="360" loading="eager" alt="Salle de bains à Pessac avec sol à effet bois, douche et meuble vasque"></button></div><div class="progression-card__body"><p class="eyebrow">Salle de bains · Pessac</p><h3>Un sol à effet bois et une douche.</h3><p>Les dernières photos montrent encore des protections et des retouches ; la séquence ne prétend pas montrer une finition parfaite.</p><button class="progression-replay" type="button" data-progress-play hidden>Lire l’évolution</button></div></article>
      <article class="progression-card" data-progress-card><div class="progression-media"><button class="progression-image-button" type="button" data-progress-image-play aria-label="Rejouer l’évolution de la salle de bains en tons minéraux"><img src="assets/images/progression/progression-sdb-03-poster.jpg" data-poster="assets/images/progression/progression-sdb-03-poster.jpg" data-gif="assets/images/progression/progression-sdb-03.gif" data-progress-image width="480" height="360" loading="eager" alt="Salle de bains en tons minéraux, progression jusqu’au meuble vasque éclairé"></button></div><div class="progression-card__body"><p class="eyebrow">Tons minéraux</p><h3>Des étapes de pose à la pièce équipée.</h3><p>Une séquence dans une même salle de bains, jusqu’à la vue équipée disponible.</p><button class="progression-replay" type="button" data-progress-play hidden>Lire l’évolution</button></div></article>
    </div><p class="progression-note">Les fondus enchaînés accompagnent le changement d’image ; les photos elles-mêmes ne sont pas transformées.</p></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Vous avez un projet similaire ?</p><h2>Parlons de votre pièce et de ce qui compte pour vous.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Me contacter <span aria-hidden="true">→</span></a></section>'''
    ),
    "conception-3d.html": (
        "Visite virtuelle d’une proposition de salle de bains en 3D | Clou & C°",
        "Visite virtuelle d’une proposition de salle de bains conçue en 3D. Projet de conception, salle de bains non réalisée.",
        "concept",
        '''<section class="page-hero page-width page-hero--concept"><div><p class="eyebrow">Conception · Maquette 3D</p><h1>Visite virtuelle d’une proposition de salle de bains en 3D.</h1><p class="page-lede">Cette vidéo fait parcourir une proposition modélisée en 3D. La salle de bains présentée n’a pas été réalisée : il s’agit d’un projet de conception, pas d’une photographie de chantier.</p><div class="concept-label"><span aria-hidden="true">◇</span><p><strong>Projet virtuel</strong><br>Une proposition complète, présentée avant toute réalisation.</p></div></div><figure class="page-hero__figure page-hero__figure--concept"><img src="assets/video/posters/proposition-salle-de-bain-3d-rougemont.jpg" alt="Vue de la douche et des revêtements dans la proposition de salle de bains en 3D" fetchpriority="high"><figcaption>Rougemont · maquette virtuelle de salle de bains</figcaption></figure></section>
    <section class="section page-width"><div class="video-feature-v02"><div class="video-frame"><video controls playsinline preload="metadata" poster="assets/video/posters/proposition-salle-de-bain-3d-rougemont.jpg" aria-label="Visite virtuelle de la proposition de salle de bains Rougemont en 3D"><source src="assets/video/selection/proposition-salle-de-bain-3d-rougemont.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo. Vous pouvez ouvrir le fichier vidéo local.</video></div><div><p class="eyebrow">Visite complète · 1 min 58</p><h2>Voir le projet dans son ensemble.</h2><p>La maquette permet de parcourir les volumes et d’observer les choix de disposition et de revêtements imaginés pour cette proposition. Elle montre aussi une autre facette du travail : concevoir un projet puis le rendre compréhensible en images.</p><p class="honesty-note"><strong>À distinguer d’une réalisation :</strong> cette salle de bains virtuelle n’existe pas comme pièce achevée.</p></div></div></section>
    <section class="section section--soft"><div class="page-width split-note"><div><p class="eyebrow">Le projet avant les travaux</p><h2>Présenter une idée, pas promettre un résultat déjà livré.</h2></div><div><p>La visite 3D sert à se représenter une proposition complète et à parler des options avant un chantier. Sa présence sur le site rend visible la capacité de conception, aux côtés des photos de réalisations réellement effectuées.</p><a class="text-link" href="galerie.html">Voir les photos de chantiers <span aria-hidden="true">→</span></a></div></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Conception de projet</p><h2>Vous souhaitez étudier une idée pour votre salle de bains ?</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Parlons-en <span aria-hidden="true">→</span></a></section>'''
    ),
    "assurances.html": (
        "Assurances professionnelles et décennale | Clou & C°",
        "Responsabilité civile professionnelle et assurance décennale de Clou & C° : périmètre, activités déclarées et attestation consultée.",
        "insurance",
        '''<header class="page-title page-width"><p class="eyebrow">Assurances · Informations vérifiables</p><h1>Des garanties expliquées, avec leur périmètre.</h1><p class="page-lede">Le nom d’une assurance compte, mais les activités déclarées, les travaux concernés et la période de validité comptent tout autant. Voici ce que signifie chaque garantie et ce que précise l’attestation consultée.</p></header>
    <section class="section page-width"><div class="assurance-cards assurance-cards-v03"><article class="assurance-card"><div class="assurance-card__mark" aria-hidden="true">RC</div><div><p class="eyebrow">Responsabilité civile professionnelle</p><h2>La responsabilité liée à l’activité.</h2><p>Le contrat consulté comprend une garantie de responsabilité civile générale visant les dommages causés à autrui du fait de l’exploitation de l’entreprise ou de fautes professionnelles, dans le cadre des activités définies au contrat.</p><p>L’étendue exacte dépend des clauses, exclusions, plafonds et activités déclarées dans l’attestation en cours.</p></div></article><article class="assurance-card"><div class="assurance-card__mark" aria-hidden="true">10</div><div><p class="eyebrow">Responsabilité civile décennale</p><h2>Pour les travaux soumis à cette obligation.</h2><p>La garantie décennale concerne certains dommages graves apparus après la réception des travaux, lorsqu’ils affectent la solidité de l’ouvrage ou le rendent impropre à sa destination. Quand elle s’applique, la période de responsabilité court pendant dix ans à compter de la réception.</p><p>Elle ne constitue pas une garantie universelle pour toutes les interventions : seuls les travaux déclarés et entrant dans le champ du contrat sont couverts.</p></div></article></div></section>
    <section class="section section--soft"><div class="page-width insurance-scope"><div><p class="eyebrow">Activités indiquées sur l’attestation consultée</p><h2>Agencements intérieurs et plâtrerie.</h2><p>Le document 2026 mentionne les agencements intérieurs, dont les cuisines et les salles de bains, ainsi que la plâtrerie-staff-stuc-gypserie. Il indique une zone d’intervention en France métropolitaine et dans les DROM, pour des techniques courantes ; les travaux exceptionnels ou inhabituels sont à faire confirmer au préalable.</p></div><div class="insurance-document-panel"><a class="insurance-period insurance-period--link" href="assets/documents/attestation-assurance-2026.pdf" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir l’attestation d’assurance décennale et de responsabilité civile professionnelle 2026 au format PDF"><p class="eyebrow">Attestation consultée · PDF</p><strong>Du 1<sup>er</sup> janvier au 31 décembre 2026</strong><span>Assureur principal indiqué : ERGO France</span><span class="insurance-open-label">Ouvrir l’attestation <b aria-hidden="true">↗</b></span><small>La pièce complète s’ouvre dans un nouvel onglet. Cette référence annuelle devra être remplacée avant toute publication ultérieure.</small></a><a class="insurance-download-link" href="assets/documents/attestation-assurance-2026.pdf" download="Attestation-Assurance-Clou-Cie-2026.pdf">Télécharger l’attestation PDF <span aria-hidden="true">↓</span></a></div></div></section>
    <section class="section page-width"><div class="insurance-steps"><div><p class="eyebrow">Avant le démarrage</p><h2>Vérifier que le devis correspond au chantier.</h2><p>Pour les travaux relevant de l’assurance décennale obligatoire, l’attestation doit être remise avant l’ouverture du chantier et jointe au devis et à la facture. Elle permet de vérifier l’assureur, la période de validité et les activités garanties.</p><a class="text-link" href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2034" target="_blank" rel="noopener noreferrer">Lire les informations de Service-Public.fr <span aria-hidden="true">↗</span></a></div><div class="insurance-check"><strong>Pour un projet précis</strong><p>Le périmètre de l’assurance est vérifié selon les travaux envisagés et l’attestation applicable. En cas de doute sur une intervention ou une technique particulière, il faut obtenir confirmation avant le démarrage.</p><a class="button button--gold" href="contact.html#demander-un-devis">Parler de mon projet <span aria-hidden="true">→</span></a></div></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Un projet de rénovation</p><h2>Les travaux prévus et les garanties se regardent ensemble.</h2></div><a class="button button--light" href="contact.html#demander-un-devis">Présenter mon projet <span aria-hidden="true">→</span></a></section>'''
    ),
    "videotheque.html": (
        "Vidéothèque de projets | Clou & C° Bordeaux",
        "Quelques vidéos sélectionnées de projets de rénovation, de conception et de salles de bains à Bordeaux et en Gironde.",
        "videos",
        '''<header class="page-title page-width"><p class="eyebrow">Vidéothèque · Séquences sélectionnées</p><h1>Voir les pièces et les étapes en mouvement.</h1><p class="page-lede">Les vidéos montrent des moments différents : plans, étapes de pose ou pièce équipée. Les durées complètes sont indiquées avant lecture.</p></header>
    <section class="section page-width"><div class="video-library-feature"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/proposition-salle-de-bain-3d-rougemont.jpg" aria-label="Proposition de salle de bains en 3D, projet virtuel"><source src="assets/video/selection/proposition-salle-de-bain-3d-rougemont.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div><p class="eyebrow">Projet de conception · 1 min 58</p><h2>Visite virtuelle d’une proposition de salle de bains en 3D.</h2><p>Une proposition conçue en 3D, pour visiter une pièce qui n’a pas été réalisée.</p><a class="text-link" href="conception-3d.html">En savoir plus sur cette maquette <span aria-hidden="true">→</span></a></div></div></section>
    <section class="section section--soft"><div class="page-width"><div class="section-heading"><p class="eyebrow">Autres séquences sélectionnées</p><h2>Chantiers filmés et études de projet.</h2><p>Chaque vidéo indique ce qu’elle montre : plans et volumes, cuisine équipée ou salle de bains. Choisissez une séquence pour la lancer.</p></div><div class="video-grid">
      <article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/etude-volumes-cheze.jpg" aria-label="Étude de volumes du projet Cheze"><source src="assets/video/selection/etude-volumes-cheze.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Conception · 00:42</p><h3>Étude des volumes · Cheze</h3><p>Une courte séquence de plans et de volumes.</p></div></article>
      <article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/cuisine-masse.jpg" aria-label="Cuisine rénovée, chantier Masse"><source src="assets/video/selection/cuisine-masse.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Cuisine · 02:19</p><h3>Cuisine · chantier Masse</h3><p>Une cuisine équipée, filmée dans son ensemble.</p></div></article>
      <article class="video-card"><div class="video-frame"><video controls playsinline preload="none" poster="assets/video/posters/salle-de-bain-david-talence.jpg" aria-label="Salle de bains, chantier David à Talence"><source src="assets/video/selection/salle-de-bain-david-talence.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo.</video></div><div class="video-card__body"><p class="eyebrow">Salle de bains · 04:05</p><h3>Salle de bains · David, Talence</h3><p>Une séquence de travaux et de vues de la pièce équipée.</p></div></article>
    </div><p class="media-note">Les autres vidéos sélectionnées restent dans le dossier Windows source. Elles pourront compléter cette page après choix des extraits à montrer.</p></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Projets réels et conception</p><h2>Découvrir aussi les photos et les progressions de salle de bains.</h2></div><a class="button button--light" href="galerie.html">Voir les réalisations <span aria-hidden="true">→</span></a></section>'''
    ),
    "savoir-faire.html": (
        "Savoir-faire et méthode de rénovation | Clou & C°",
        "Comment se prépare et se déroule un projet de rénovation de cuisine ou de salle de bains avec Clou & C° à Bordeaux.",
        "method",
        '''<header class="page-title page-width"><p class="eyebrow">Savoir-faire · Méthode</p><h1>Un chantier se prépare avant la première dépose.</h1><p class="page-lede">Comprendre la pièce, cadrer le projet puis dérouler les étapes dans le bon ordre : c’est la base d’une rénovation expliquée et suivie.</p></header>
    <section class="section page-width"><ol class="method-steps"><li><span>01</span><div><h2>Écouter et observer.</h2><p>Comprendre vos habitudes, vos priorités, les dimensions et les contraintes du logement.</p></div></li><li><span>02</span><div><h2>Définir ce qui est prévu.</h2><p>Poser le périmètre de la rénovation, les équipements, les matériaux envisagés et l’enveloppe à respecter.</p></div></li><li><span>03</span><div><h2>Préparer l’ordre des travaux.</h2><p>Dépose, préparation des supports, réseaux, revêtements et équipements s’enchaînent selon la configuration du chantier.</p></div></li><li><span>04</span><div><h2>Réaliser et suivre.</h2><p>Les étapes sont expliquées ; les détails techniques et les finitions sont regardés dans leur contexte.</p></div></li></ol></section>
    <section class="section section--soft"><div class="page-width split-note"><div><p class="eyebrow">Une rénovation à votre mesure</p><h2>Le devis décrit le projet concret.</h2></div><div><p>Le coût dépend de l’état du logement, de l’étendue des travaux, des équipements et des matériaux choisis. Le devis précise les prestations prévues pour que le projet soit compréhensible avant le démarrage.</p><p>Une proposition ne doit pas laisser croire qu’un niveau de finition ou de fourniture correspond à tous les budgets.</p><a class="text-link" href="contact.html#demander-un-devis">Présenter votre projet <span aria-hidden="true">→</span></a><div class="method-assurance-link"><strong>Assurances et attestations</strong><p>Décennale et responsabilité civile professionnelle : comprendre le champ déclaré.</p><a class="text-link" href="assurances.html">Voir les garanties <span aria-hidden="true">→</span></a></div></div></div></section>
    <section class="section page-width"><div class="service-tiles service-tiles--compact"><a class="service-tile" href="cuisines.html"><img src="assets/images/projets/cuisine-ilot-clair.webp" alt="Cuisine claire avec îlot" loading="lazy"><span class="service-tile__body"><span class="eyebrow">Cuisine</span><strong>Implantation, rangements et finitions.</strong><span>Découvrir <b aria-hidden="true">→</b></span></span></a><a class="service-tile" href="salles-de-bains.html"><img src="assets/images/projets/salle-de-bain-double-vasque-beige.webp" alt="Salle de bains avec double vasque et parement beige" loading="lazy"><span class="service-tile__body"><span class="eyebrow">Salle de bains</span><strong>Agencement et détails techniques.</strong><span>Découvrir <b aria-hidden="true">→</b></span></span></a></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Un projet à étudier</p><h2>Commençons par comprendre ce que vous souhaitez changer.</h2></div><a class="button button--light" href="contact.html">Prendre contact <span aria-hidden="true">→</span></a></section>'''
    ),
    "a-propos.html": (
        "À propos de Clou & C° | Artisan rénovation à Bordeaux",
        "Patrick Mazelaygue accompagne depuis 2005 des projets de rénovation de cuisines et de salles de bains à Bordeaux et en Gironde.",
        "about",
        '''<header class="page-title page-width"><p class="eyebrow">Clou &amp; C° · Bordeaux</p><h1>Un artisan, un interlocuteur pour votre projet.</h1><p class="page-lede">Patrick Mazelaygue accompagne depuis 2005 des projets de rénovation de cuisines et de salles de bains à Bordeaux et en Gironde.</p></header>
    <section class="section page-width"><div class="about-layout"><div class="about-mark"><span>Clou</span><i>&amp;</i><span>C°</span><small>Rénovation · Bordeaux</small></div><div><p class="eyebrow">Une relation directe</p><h2>Comprendre la demande avant de proposer une solution.</h2><p>Chaque logement a ses dimensions, ses contraintes et ses priorités. Le premier échange sert à préciser ce qui compte pour vous, ce qui doit être conservé et le niveau de travaux envisagé.</p><p>La rénovation s’appuie sur les gestes d’artisan, mais aussi sur la capacité à organiser et à présenter un projet dans son ensemble. La proposition de salle de bains en 3D en est un exemple distinct des chantiers réalisés.</p><a class="text-link" href="conception-3d.html">Découvrir la proposition en 3D <span aria-hidden="true">→</span></a></div></div></section>
    <section class="section section--soft"><div class="page-width split-note"><div><p class="eyebrow">Deux spécialités</p><h2>Cuisines et salles de bains.</h2></div><div><p>Les interventions complémentaires de plomberie et d’électricité s’inscrivent dans les projets de rénovation, dont elles ne remplacent pas les deux spécialités principales. Leur périmètre est précisé selon les travaux envisagés et les activités déclarées à l’assurance.</p><a class="text-link" href="assurances.html">Découvrir les assurances professionnelles <span aria-hidden="true">→</span></a></div></div></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Bordeaux · Gironde</p><h2>Parlons de la pièce que vous souhaitez rénover.</h2></div><a class="button button--light" href="contact.html">Me contacter <span aria-hidden="true">→</span></a></section>'''
    ),
    "contact.html": (
        "Contact et demande de devis | Clou & C° Bordeaux",
        "Contacter Clou & C° à Bordeaux pour présenter un projet de rénovation de cuisine ou de salle de bains.",
        "contact",
        '''<header class="page-title page-width"><p class="eyebrow">Contact · Bordeaux &amp; Gironde</p><h1>Parlons de votre projet.</h1><p class="page-lede">Quelques lignes sur la pièce, vos idées et les travaux envisagés suffisent pour commencer l’échange.</p></header>
    <section class="section page-width contact-layout"><div class="contact-panel"><p class="eyebrow">Clou &amp; C°</p><h2>Un échange direct.</h2><a class="contact-line contact-line--large" href="tel:+33631909535">06 31 90 95 35</a><a class="contact-line" href="mailto:clou-cie@hotmail.fr">clou-cie@hotmail.fr</a><address>85, rue de Lacanau<br>33200 Bordeaux</address><div class="contact-note"><span aria-hidden="true">↗</span><p>Les projets concernent la rénovation de cuisines et de salles de bains à Bordeaux et en Gironde.</p></div></div>
      <form class="contact-form" id="demander-un-devis" data-contact-form data-email="clou-cie@hotmail.fr"><p class="eyebrow">Votre message</p><h2>Présenter mon projet</h2><p>Le bouton ouvrira votre messagerie avec le message prérempli ; rien n’est envoyé depuis cette page.</p><label for="name">Votre nom</label><input id="name" name="name" autocomplete="name" required><label for="email">Votre e-mail</label><input id="email" name="email" type="email" autocomplete="email" required><label for="project">Le projet concerne</label><select id="project" name="project" required><option value="" selected disabled>Choisir une option</option><option>Une cuisine</option><option>Une salle de bains</option><option>Une cuisine et une salle de bains</option><option>Une proposition de conception en 3D</option><option>Une question sur les assurances</option><option>Autre question</option></select><label for="message">Votre message</label><textarea id="message" name="message" rows="5" placeholder="Quelques mots sur votre logement, vos envies et vos contraintes…"></textarea><button class="button button--gold" type="submit">Préparer mon e-mail <span aria-hidden="true">→</span></button><p class="form-note" data-form-note aria-live="polite"></p></form></section>
    <section class="closing-cta page-width"><div><p class="eyebrow">Pour préparer l’échange</p><h2>Vous pouvez déjà noter vos dimensions, vos priorités et votre enveloppe.</h2></div><a class="button button--light" href="galerie.html">Voir les réalisations <span aria-hidden="true">→</span></a></section>'''
    ),
}


LEGAL_FILES = {
    "mentions-legales.html": ("Mentions légales | Clou & C°", "Mentions légales du site Clou & C°."),
    "politique-cookies.html": ("Politique relative aux cookies | Clou & C°", "Informations relatives aux cookies du site Clou & C°."),
    "politique-confidentialite.html": ("Politique de confidentialité | Clou & C°", "Informations sur la confidentialité du site Clou & C°."),
    "conditions-utilisation.html": ("Conditions d’utilisation | Clou & C°", "Conditions d’utilisation du site Clou & C°."),
}


def main():
    legal_mains = {}
    for filename in LEGAL_FILES:
        old = (ROOT / filename).read_text(encoding="utf-8")
        match = re.search(r"<main\b.*?</main>", old, flags=re.S | re.I)
        if match:
            legal_mains[filename] = match.group(0)

    for filename, (title, description, current, content) in PAGES.items():
        (ROOT / filename).write_text(
            document(filename, title, description, current, content, schema=(filename == "index.html")),
            encoding="utf-8",
        )

    for filename, (title, description) in LEGAL_FILES.items():
        raw_main = legal_mains.get(filename, '<main id="contenu" class="page-width legal-page"><p class="legal-draft">Page juridique à compléter et à valider avant toute mise en ligne.</p></main>')
        (ROOT / filename).write_text(
            document(filename, title, description, "legal", raw_main),
            encoding="utf-8",
        )

    sitemap = ["index.html", *PAGES.keys(), *LEGAL_FILES.keys()]
    sitemap = list(dict.fromkeys(sitemap))
    urls = "\n".join(
        f"  <url><loc>{BASE_URL + ('/' if name == 'index.html' else '/' + name)}</loc></url>"
        for name in sitemap
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
