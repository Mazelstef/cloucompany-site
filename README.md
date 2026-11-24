# Clou & C° — proposition indépendante V55

Cette version locale reprend V54 sans dépendre de Wix. Elle a été créée dans un nouveau dossier Windows ; V54 et les versions précédentes restent intactes. C’est un site statique en HTML, CSS et JavaScript. Elle n’a pas été publiée.

## Parcours

- index.html — accueil court : activité, garanties, puis accès aux deux spécialités
- savoir-faire.html — étapes du chantier, attestation décennale et lien vers le journal
- cuisines.html — aperçu cuisine et accès aux photos de chantiers
- salles-de-bains.html — choix de matières et accès aux photos et étapes
- galerie.html — photos, trois évolutions photographiées et deux vidéos
- galerie-complete.html — « Mon métier, ma passion » : deux diaporamas indépendants en diagonale, avec pause et affichage plein écran
- a-propos.html — journal de chantier et flipbook en 14 pages
- contact.html — coordonnées directes par e-mail et téléphone
- assurances.html — détail des assurances professionnelles et accès au PDF annuel
- videotheque.html, conception-3d.html et chantier.html — pages de transition vers les contenus regroupés
- Les pages juridiques restent disponibles en pied de page

Ouvrir index.html dans un navigateur. Les fichiers locaux suffisent pour parcourir les pages ; aucun paquet à installer n’est nécessaire.

## Direction éditoriale

La V06 a ajouté à l’accueil un passage de l’inspiration au chantier. La V07 donne la place principale au journal de rénovation. La V08 reprend le logo original Clou & Cie fourni par Patrick. La V09 clarifie l’accès au flipbook : le bouton principal s’intitule « Feuilleter le flipbook » et ouvre le lecteur en ligne ; un seul lien secondaire télécharge le PDF complet. Le lecteur du journal reste intégré près du début du parcours, sur la page « De l’envie au chantier ». La V10 corrige la ponctuation et resserre l’introduction de `savoir-faire.html`. La V11 ajoute un repère de couleur au bouton actif du bandeau, relie les aperçus de cuisine et de salle de bains à leurs pages dédiées, et retire les renvois redondants vers la galerie générale. Les espaces autour des séquences et des appels à l’action sont resserrés ; les titres et textes alternatifs des réalisations ne mentionnent aucun client. La V14 resserre le pied de page en répartissant les liens « Découvrir » sur deux colonnes. Partout où la marque Clou & Cie apparaît sous forme de logo, elle est accompagnée de Monsieur Clou. La V15 simplifie la navigation, rend les animations et vidéos accessibles, place le journal dans le parcours client-artisan et met l’assurance en évidence dans « Nos services ». La V23 harmonise les légendes cuisine, fait revenir les accès de galerie au titre et à ses quatre boutons, réserve les GIFs au survol ou à une action volontaire et agrandit légèrement le texte du bandeau gris sur ordinateur. La mise en page reprend le bandeau V15 fourni, puis laisse une place centrale aux photos réelles de chantier. Les tons crème, pierre et bois restent discrets pour que le travail soit au premier plan. Les textes décrivent les images sans promettre un résultat luxueux ni un prix forfaitaire. La laque est citée comme une finition parmi d’autres pour les cuisines. Pour les salles de bains, travertin et terrazzo sont présentés comme des pistes pour les murs ; les sols évoquent le grès cérame beige ou l’imitation chêne. Les légendes ne prétendent pas identifier une matière qui n’a pas été confirmée.

## Médias conservés dans cette proposition

- Bandeau V15 sans boutons : `assets/images/bandeau-superieur-v15-sans-boutons.png`, copie web du PNG fourni par Patrick.
- Logo Clou & Cie accompagné de Monsieur Clou, fourni par Patrick : `assets/images/identite/logo-clou-cie-monsieur-clou.png`. Le PNG original est conservé ; ses marges transparentes sont cadrées par CSS.
- Cinq photos sélectionnées : deux cuisines et trois salles de bains sous `assets/images/projets/`.
- Trois GIFs validés de progression de salles de bains et leurs affiches sous `assets/images/progression/`. Ils restent sur leur affiche à l’ouverture ; une seule séquence se joue à la fois, au survol ou sur demande. En mode de réduction des animations, l’affiche reste fixe jusqu’à une demande de lecture.
- Trois vidéos visibles avec des noms publics neutres : le projet virtuel 3D complet, un extrait réel de salle de bains d’une minute, et une rénovation de cuisine. Aucun client n’est nommé dans les légendes. Les originaux et V14 restent intacts.
- Journal complet de rénovation : `assets/documents/journal-renovation-salle-de-bains.pdf` (14 pages), avec sa couverture sous `assets/images/journal/`. Le flipbook Heyzine est mis en avant sur `a-propos.html`, désormais intitulée « De l’envie au chantier ».

Les médias ont été copiés depuis les sélections et dossiers locaux ; aucun original de chantier n’a été déplacé ou modifié. La vidéothèque n’intègre que quelques vidéos pour garder une entrée accessible. Les vidéos plus longues et les autres médias sélectionnés peuvent être éditorialisés ensuite.

## Assurances — source et limite temporelle

La page reprend l’attestation combinée de responsabilité civile professionnelle et décennale consultée pour 2026. Elle indique une validité du 1er janvier au 31 décembre 2026, l’assureur principal ERGO France, et les activités déclarées d’agencements intérieurs (dont cuisines et salles de bains) et de plâtrerie-staff-stuc-gypserie. La carte de l’attestation ouvre le PDF complet dans un nouvel onglet ; un lien distinct permet aussi de le télécharger. Le PDF, copié sans modification dans `assets/documents/attestation-assurance-2026.pdf`, est le document original et contient ses propres informations nominatives et contractuelles. Remplacer le document ainsi que la période, l’assureur et les activités par ceux de l’attestation en cours avant toute mise en ligne après le 31 décembre 2026. Pour un travail précis, vérifier le champ d’application de l’attestation et du contrat ; ne pas étendre automatiquement ces activités à la plomberie, à l’électricité ou à toute autre intervention.

Les photos WebP récupérées des sélections sont de définition modeste : la plus large fait 800 px, et l’une fait 346 px de large. Elles servent ici à juger les pages et le choix éditorial ; retrouver les photos sources en pleine résolution améliorerait la version publiée. L’une des photos de salle de bains est en pleine résolution.

## Bandeau

Le bandeau V15 sans boutons fourni par Patrick le 10 novembre 2026 est copié vers `assets/images/bandeau-superieur-v15-sans-boutons.png` (1920 × 946 px). Sur ordinateur, sept liens HTML reprennent la place des anciens boutons : gris avec lettres noires au repos, noir avec lettres blanches pour la page active. Le menu textuel sert de navigation sur petit écran. Les trois animations d’ouverture responsive décrites dans `assets/video/README.txt` ne sont pas disponibles dans cette V13 ; le bandeau fixe reste visible.

## À confirmer avant toute mise en ligne

- Le domaine canonique utilisé dans les métadonnées (`https://www.cloucompany.com/`).
- Les coordonnées, l’identité professionnelle et les mentions légales reprises du prototype.
- Les textes de confidentialité, cookies, conditions d’utilisation et hébergement correspondant au nouvel hébergeur.
- Le choix final des photos, des séquences vidéos et des légendes.

## Génération

`tools/build_v15.py` décrit les changements apportés à la copie de V14 ; les styles propres à V15 sont dans `assets/css/v15.css`. La V15 ne modifie ni V14 ni les originaux. Le PDF du journal et le logo original sont des copies locales non modifiées. Le script ne change pas les dossiers Windows V01 à V13 ni les originaux.


## V15 — parcours et contenus remis en évidence

- Le bandeau conserve sept choix clairs : Accueil, Nos services, Cuisines, Salles de bains, Réalisations, De l’envie au chantier et Contact. Le bouton « Demander un devis » a été retiré ; les appels au contact décrivent une prise de contact et un formulaire qui prépare un e-mail.
- « De l’envie au chantier » réunit l’échange client-artisan et le flipbook en 14 pages. Le journal apparaît immédiatement après une introduction courte ; le PDF reste téléchargeable. L’exemple indique 150 heures sur 180 pour les étapes qui deviennent invisibles et précise que ces durées décrivent un chantier particulier.
- « Nos services » reprend les quatre étapes convenues et donne un accès direct à l’attestation d’assurance, dont le périmètre reste expliqué.
- « Réalisations » réunit les photos, les trois animations rejouables, la visite 3D (proposition non réalisée) et un extrait réel de salle de bains. Le clip d’une minute commence après l’écran de titre qui nomme les clients. La vidéothèque garde une sélection courte, sans patronymes dans ses légendes.
- Le script JavaScript a été réécrit pour supprimer les déclarations dupliquées responsables de son arrêt, afin que l’état actif des liens et le lancement/rejeu des GIFs fonctionnent.


## V16 — décennale rendue visible

- Ajout d’un tampon rouge circulaire « Décennale » sur l’accueil et dans « Nos services ». Chaque tampon ouvre directement l’attestation 2026 en PDF dans un nouvel onglet.
- Le texte invite à vérifier les activités déclarées, la période de validité et les limites de l’assurance. Les formulations restent liées au document consulté et n’affirment pas que la décennale couvre tout défaut ou tout chantier.
- V16 est créée depuis la copie V15 ; les versions antérieures et les originaux restent intacts. Avant publication après le 31 décembre 2026, remplacer l’attestation annuelle et son lien.

## V17 — tampon décennale au premier regard

- Le tampon rouge cliquable est placé dans l’espace blanc immédiatement sous le bandeau supérieur, aligné à droite et avant le titre d’accueil. Son visuel SVG n’affiche que « VOTRE GARANTIE DÉCENNALE », sans année, format de fichier ni consigne d’ouverture. Au survol et au focus clavier, il se soulève et s’agrandit légèrement pour signaler l’action ; le clic ouvre l’attestation annuelle.
- Sur « Nos services », le même repère est placé sous le titre et avant les étapes de méthode.
- V17 est créée depuis V16 ; V26 et les versions précédentes restent intactes. L’attestation annuelle devra être renouvelée avant publication après sa période de validité.

## V19 — page Réalisations plus lisible

- Créée comme nouveau dossier Windows depuis V18 ; V18 est conservée intacte.
- L’introduction annonce les quatre parties de la page et un sommaire compact mène directement aux cuisines, salles de bains, progressions de chantier et vidéos.
- Les titres nomment ce que chaque partie montre. La proposition 3D non réalisée précède l’extrait de chantier réel pour distinguer clairement projet virtuel et travaux filmés.
- Les espaces verticaux de la page sont resserrés, tout en gardant des fonds alternés pour marquer les transitions.
- La vidéo de proposition 3D est encore silencieuse dans cette copie en attente des deux fichiers audio indiqués dans `assets/audio/AUDIO-A-INTEGRER.txt`.

## V20 — rythme resserré sur l’ensemble du site

- Créée comme nouveau dossier Windows depuis V19 ; V26 et les versions précédentes restent intactes.
- Les espacements verticaux des pages sont réduits : sections, titres de page, introductions, appels de contact et blocs de méthode.
- Le même rythme plus resserré s’applique à toutes les pages HTML du site, y compris la page Réalisations, qui garde ses réglages déjà compacts.
- V20 reste locale et non publiée. La vidéo 3D est toujours silencieuse dans l’attente des fichiers audio prévus dans `assets/audio/AUDIO-A-INTEGRER.txt`.

## V21 — simplifier les pages et le parcours

- Créée dans un nouveau dossier Windows depuis V20 ; les versions antérieures restent intactes.
- L’accueil reprend une présentation courte : activité, deux spécialités, attestation décennale cliquable, puis accès direct aux pages Cuisine et Salle de bains.
- Chaque page a une fonction distincte. « Nos services » décrit la méthode et les garanties ; les pages Cuisine et Salle de bains restent centrées sur leur pièce ; Réalisations rassemble photos, GIFs et les deux vidéos ; « Journal de chantier » mène directement au flipbook.
- Les liens Vidéothèque et Proposition 3D mènent aux vidéos regroupées dans Réalisations ; l’ancien lien Journal de chantier mène au flipbook.
- Le pied de page est réduit aux rubriques principales et aux assurances. Le bandeau reçoit des boutons gris lisibles, avec fond noir et texte blanc sur la page active.
- La vidéo de proposition 3D est conservée sans musique, dans l’attente des fichiers audio accessibles sous licence.
## V22 — accès directs et présentation harmonisée

- Créée dans le dossier Windows V22 à partir de V21 ; V21 reste intacte. Le site est local et n’a pas été publié.
- Sur Réalisations, le titre est suivi de quatre boutons gris doux : Cuisine, Salle de bains, Étapes et Vidéos. Chaque rubrique propose un bouton « Retour en haut » qui ramène au début de la page, au-dessus du titre.
- Le petit surtitre « Réalisations · Photos et vidéos » a été retiré. Les sections nomment directement leur contenu. Les légendes des autres photos restent sous les images ; « Îlot central, plan contrasté, retour bois » apparaît sur la photo correspondante.
- Les boutons du site adoptent un gris doux et des coins arrondis ; les libellés des liens du bandeau sont plus grands et mieux répartis. Les deux actions de l’accueil ont le même statut visuel.
- La ligne beige sous le bandeau a été supprimée. Une seule mention de l’activité et de la zone d’intervention apparaît dans la bande grise, devant l’image qui conservait l’ancien texte.
- Les petits surtitres répétés ont été retirés au-dessus des titres de l’accueil, des services, de Cuisine, de Salle de bains et du Journal de chantier. La photo d’accueil de la page Cuisine utilise la vue d’ensemble ; le détail de l’îlot reste dans Réalisations.
- Vérification manuelle locale effectuée : les quatre liens de rubrique et les retours au haut de page fonctionnent ; le bandeau et les boutons gris sont lisibles ; le flipbook se charge. Le GIF conserve son mécanisme de rejeu au clic. La vidéo de proposition 3D reste sans musique tant que le fichier audio n’est pas disponible.

## V23 — retouches de galerie et musique de la visite 3D

V23 est une copie de V22 dans un nouveau dossier Windows ; V22 reste intacte. Sur la page Réalisations, les quatre boutons ronds ne montrent qu’une flèche vers le haut et ramènent au titre et aux quatre accès. Les deux légendes de cuisine sont placées sous les photos dans le même style. Les animations restent sur leurs affiches au chargement et une seule joue à la fois lorsqu’on survole une carte ou qu’on la relance. Le libellé du bandeau gris est légèrement agrandi sur ordinateur.

La visite virtuelle utilise le morceau Natural de 331music fourni par Patrick. Le mix réduit le niveau de la musique de 12 dB, avec un fondu d’entrée de 1,8 s et un fondu de sortie de 3 s. La vidéo reste à sa vitesse d’origine (1 min 58) ; la piste audio de 2 min est raccourcie pour la rejoindre. Le MP4 silencieux d’origine est conservé à côté du MP4 sonorisé. Le fichier MP3 séparé n’est pas ajouté au site. V23 reste locale et non publiée ; Patrick pourra écouter le rendu final dans son navigateur.
## V24 — simplifier le haut des pages et adoucir la musique

V24 est une copie de V23 ; V26 et les versions précédentes restent intactes. Les petits surtitres placés juste avant les titres principaux ont été retirés des en-têtes qui en comportaient. Le texte de la bande grise est agrandi. La taille des grands titres noirs reste inchangée ; les espacements entre la bande et ces titres sont resserrés sur les pages concernées, sans modifier celui de Réalisations, que Patrick a validé.

Les légendes de la photo d’accueil et des photos d’introduction Cuisine et Salle de bains apparaissent désormais sous les images, jamais dessus. Les légendes de la galerie restent sous les photos. Les quatre accès de Réalisations et ses flèches rondes sont conservés.

La musique Natural de 331music de la visite 3D est abaissée de 24 dB par rapport au fichier fourni, avec des fondus en entrée et en sortie. La vidéo de chantier et la vitesse de la visite 3D ne sont pas modifiées. Le MP4 silencieux d’origine est conservé. V24 reste locale et non publiée.
## V25 — ajuster le bandeau et le son du chantier réel

V25 est une copie de V24 ; V24 et V26 et les versions précédentes restent intactes. Le texte de la bande grise est légèrement agrandi. Sur les petits écrans, il peut passer sur deux lignes afin de rester lisible.

La vidéo « Chantier réel · extrait d’une minute » utilise une copie dont le son est réduit de 8 dB. Le fichier de départ est conservé séparément dans V25. La musique de la visite 3D reste au niveau réglé en V24.

V25 reste locale et non publiée.
## V26 — préserver le cadrage des photos d’introduction

V26 est une copie de V25 ; V25 reste intacte. Le retour de Patrick sur un mauvais cadrage est interprété comme un recadrage trop serré des grandes photos d’introduction. La feuille V26 laisse ces images à leur proportion native afin de ne pas couper les bords de la photo. Les autres réglages de la V25, dont les légendes sous les images, le son réduit du chantier réel et le bandeau agrandi, sont conservés.

L’ouverture directe d’un fichier local ayant été bloquée par la politique du navigateur, l’aperçu de la page n’a pas été contrôlé dans le navigateur. Le réglage est fait à partir des images sources et des règles CSS. V26 reste locale et non publiée.
## V27 — inverser les blocs de garantie sur ordinateur

V27 est une copie de V26 ; V26 reste intacte. Dans la section « Avant le démarrage » de la page Assurances, le bloc « Pour un projet précis » passe à gauche et le texte sur la vérification du devis à droite à partir de 961 px. La disposition sur tablette et mobile est conservée. V27 reste locale et non publiée.
## V28 — harmoniser les marges horizontales des introductions

V28 est une copie de V27 ; V27 reste intacte. Les en-têtes de page qui ont la classe page-title page-width reprennent maintenant la largeur maximale de la grille commune (--page, 1 180 px), comme les sections qui les suivent. Les introductions Cuisine et Salle de bains étaient déjà alignées. Les pages juridiques gardent leur colonne de lecture plus étroite. V28 reste locale et non publiée.
## V29 — une seule flèche fixe pour remonter en haut

V29 est une copie de V28 ; V28 reste intacte. Sur galerie.html, les quatre liens répétés vers #realisation-top sont retirés et remplacés par une seule flèche fixe « ↑ » en bas à droite de l’écran. Elle reste accessible pendant le défilement et ramène au titre et aux rubriques. Le lien d’ancrage natif ne nécessite pas de JavaScript et conserve le défilement réduit. V29 reste locale et non publiée.

## V30 — aligner la section Étapes sur les sections voisines

V30 est une copie de V29 ; V29 reste intacte. Sur `galerie.html`, la section « Étapes » combine `.page-width` et `.progression-section`. La marge `margin: 52px 0 62px` de cette dernière annulait le centrage horizontal prévu par `.page-width`. `v30.css` remet les marges horizontales à `auto` et garde les espacements verticaux existants, afin d’aligner Étapes sur Cuisine, Salle de bains et Vidéos. La flèche fixe de V29 est conservée. V30 reste locale et non publiée.

## V31 — pied de page responsive

V31 est une copie de V30 ; V30 reste intacte. Le pied de page garde trois colonnes au-dessus de 960 px, passe à deux colonnes sur tablette avec la marque sur toute la rangée, puis à une colonne sur mobile à 640 px et moins. Les listes de liens passent à une colonne sous 380 px. Les contenus de grille peuvent se réduire et les liens longs se replient pour éviter les débordements. V31 reste locale et non publiée.

## V32 — aligner le bandeau des heures sur le flipbook

V32 est une copie de V31 ; V31 reste intacte. Sur `a-propos.html`, le bandeau « 150 h sur 180 h » sort du bloc de titre limité à 920 px. Il reprend toute la largeur du conteneur du lecteur, comme la section du flipbook placée dessous. Le titre et son texte gardent leur largeur de lecture, et l’empilement mobile du bandeau est conservé. Les 15 pages chargent `v32.css`. V32 reste locale et non publiée.
## V33 — remplacer le formulaire par les coordonnées directes

V33 est une copie de V32 ; V32 reste intacte. Sur `contact.html`, le formulaire, ses champs, ses libellés et son bouton disparaissent. L’adresse e-mail et le numéro de téléphone, déplacés de la colonne gauche vers la carte de droite, restent cliquables et utilisent une police monospace. La gauche conserve l’adresse de l’atelier et le contexte du projet. L’ancre `#presenter-mon-projet` est conservée pour les appels à l’action des autres pages. Le traitement de soumission `mailto:` et ses styles devenus inutiles sont retirés. Les 15 pages chargent `v33.css`. V33 reste locale et non publiée.
## V34 — placer le menu burger dans le header

V34 est une copie de V33 ; V33 reste intacte. Sur tablette et mobile (jusqu’à 1 024 px), le burger est superposé en haut à droite du bandeau. La barre de navigation séparée et la navigation d’image sont remplacées par un seul bouton iconique ; le logo n’est pas répété. Le menu s’ouvre sous le bouton, conserve les liens et met à jour son nom accessible avec son état. Les 15 pages chargent `v34.css`. V34 reste locale et non publiée.

## V35 — garder la navigation visible au défilement

V35 est une copie de V34 ; V34 reste intacte. Le grand bandeau reste au sommet de page. Quand le bandeau approche du haut de la fenêtre, une barre compacte apparaît et reste fixe : logo et liens sur ordinateur, logo et bouton burger sur tablette et mobile. Le menu burger reste ouvrable dans cette barre. Les liens vers les sections tiennent compte de sa hauteur. Les 15 pages chargent v35.css. V35 reste locale et non publiée.

## V36 — ouvrir les évolutions en modale

V36 est une copie de V35 ; V35 reste intacte. Dans la section Étapes de galerie.html, les trois cartes gardent une image fixe et un bouton dédié. Seul ce bouton ouvre une modale avec le titre à gauche, la fermeture à droite et un carrousel manuel de six photos. Les trois anciens déclencheurs au survol ou sur image sont retirés. La modale ferme avec la croix, le clic sur le fond ou Échap, et revient au bouton qui a ouvert la fenêtre. Les 15 pages chargent v36.css. V36 reste locale et non publiée.

## V37 — voir les évolutions en plein écran

V37 est une copie de V36 ; V36 reste intacte. La modale de la section Étapes ajoute un bouton Plein écran à gauche de la croix. Il étend la modale au viewport, avec un retour par le bouton Quitter, Échap ou la fermeture. Les navigateurs compatibles utilisent le mode plein écran natif ; une présentation plein viewport reste disponible en remplacement. Le carrousel et ses contrôles restent accessibles. Les 15 pages chargent v37.css. V37 reste locale et non publiée.

## V38 — cadrer les photos verticales
V38 est une copie de V37 ; V37 reste intacte. Les séquences portrait étaient intégrées dans des fichiers 4:3 avec des bandes latérales, puis affichées dans un cadre paysage en contain. La modale reconnaît maintenant les vues portrait et leur donne un cadre 3:4 ajusté à l'espace entre les flèches. Les bandes latérales disparaissent, les proportions sont conservées et les vues paysage ne changent pas. Les 15 pages chargent v38.css. Vérification statique des vues et des liens ; aucun aperçu navigateur local n'a été réalisé. V38 reste locale et non publiée.
## V39 — menu mobile animé
V39 est une copie de V38 ; V38 reste intacte. Sur téléphone, le bouton rond arrive depuis le coin inférieur droit et se pose au bord gauche de la bande grise. Le plus pivote en croix à l’ouverture d’un panneau doré coulissant depuis la gauche, avec voile sombre et fermeture par croix, fond, lien ou touche Échap. Le menu tablette reste en place. Le mouvement initial respecte la préférence de réduction des animations. Les 15 pages chargent v39.css ; version locale et non publiée.
## V40 — nettoyer les pages juridiques
V40 est une copie de V39 ; V39 reste intacte. Les notes destinées au développeur ont été retirées des mentions légales, de la politique sur les cookies, de la politique de confidentialité et des conditions d’utilisation. Les formulations relatives au contact ont été alignées sur les liens directs par e-mail et téléphone, sans formulaire sur le site. Le bloc d’hébergement provisoire a été supprimé ; le fournisseur devra être ajouté lorsqu’il sera choisi. Les 15 pages conservent v39.css. V40 reste locale et non publiée.

## V41 — galerie complète en deux carrousels

V41 est une copie de V40 ; V40 reste intacte. La page dédiée `galerie-complete.html` propose deux carrousels : 26 photos de chantiers (cuisine, plâtrerie et sanitaire), puis 16 visuels de plans et maquettes 3D. Les commandes fonctionnent au clic et au clavier, sans défilement automatique. Le bouton de l’accueil et celui de la page `galerie.html` y donnent accès. La page Réalisations d’origine reste en place avec ses photos, trois séquences d’évolution de salles de bains et ses deux vidéos. Les 42 fichiers WebP sont des copies des séries nommées du dossier photo fourni ; aucun original n’a été modifié. La page Wix de référence n’a pas été accessible aux outils d’inspection, donc l’ordre et les titres d’origine restent à comparer si Patrick fournit une capture. V41 reste locale et non publiée.

## V42 — deux carrousels en diagonale

V42 est une copie de V41 ; V41 reste intacte. D’après les captures fournies, la page galerie complète place le premier carrousel au nord-ouest (photo à gauche, texte à droite) et le second au sud-est (texte à gauche, visuel à droite). Une barre blanche oblique sépare les images du texte. Les deux carrousels ont leurs propres flèches, compteur et légende ; les photos verticales sont reconnues et conservées sans recadrage. La mise en page s’empile sur tablette et mobile. La page reste locale et non publiée.

## V43 — bouton Galerie ! dans la navigation

V43 est une copie de V42 ; V42 reste intacte. Le nouveau bouton « Galerie ! » mène à `galerie-complete.html` depuis la navigation du bandeau et le menu fixe, sur les pages du site. Le menu tablette/mobile reçoit également ce lien. Les huit boutons du bandeau et la navigation compacte restent ajustés aux largeurs d’écran. Le site reste local et non publié.

## V44 — nommer la page « Mon métier, ma passion »

V44 est une copie de V43 ; V43 reste intacte. Le bouton de navigation et les accès depuis l’accueil et la page Réalisations s’intitulent maintenant « Mon métier ». La page dédiée porte le titre « Mon métier, ma passion » et conserve ses deux carrousels indépendants. Les largeurs du bandeau sont équilibrées pour ce libellé. Le site reste local et non publié.

## V45 — lecture automatique et plein écran

V45 est une copie de V44 ; V44 reste intacte. Les deux carrousels indépendants avancent automatiquement toutes les 1,5 seconde. Chaque carrousel a sa commande Pause/Reprendre et ses flèches. Cliquer sur une photo arrête son défilement et ouvre cette photo en plein écran ; la fermeture revient à la même position, en pause. L’API plein écran native est utilisée quand elle est disponible, avec une fenêtre plein écran de remplacement. La lecture automatique reste désactivée lorsque le système préfère réduire les animations. Le site reste local et non publié.

## V46 — lecture mobile et commandes tactiles

V46 est une copie de V45 ; V45 reste intacte. La feuille `assets/css/v46.css`, chargée par les 16 pages, réduit les titres de page sur téléphone, ajuste les intertitres et le texte des carrousels, permet aux liens longs de se replier et agrandit les commandes des carrousels à 44 × 44 px. L’indication « Plein écran » passe en haut de l’image sur les petits écrans pour ne pas se superposer aux commandes ; la modale respecte les zones de sécurité des téléphones. L’aperçu visuel local n’a pas pu être ouvert par l’outil navigateur ; ces changements ont été vérifiés dans les sources CSS et HTML. Le site reste local et non publié.

## V47 — légende courte pour chaque photo

V47 est une copie de V46 ; V46 reste intacte. Sur `galerie-complete.html`, les libellés génériques « Cuisine », « Plâtrerie » et « Aménagement sanitaire » sont remplacés par une courte légende distincte pour chacune des 42 images des deux carrousels. La même légende apparaît sous la photo et en haut à gauche de son affichage plein écran ; elle sert aussi de texte alternatif. Les noms de clients présents sur certains plans ne sont pas repris. V47 reste locale et non publiée.

## V48 — retirer les mentions qui ne sont pas des commandes

V48 est une copie de V47 ; V47 reste intacte. Sur `galerie-complete.html`, les repères visibles « Nord-Ouest · chantiers réalisés » et « Sud-Est · plans et projets 3D » sont retirés, ainsi que les badges « Plein écran » posés sur les images. Le clic sur chaque photo continue d’ouvrir celle-ci en plein écran. L’aide au-dessus des carrousels ne conserve que l’information utile sur le défilement automatique et la commande Pause. Les styles devenus inutiles des badges sont supprimés. V48 reste locale et non publiée.
## V49 — améliorer le parcours de la galerie

V49 est une copie de V48 ; V48 reste intacte. Dans galerie.html, le bouton « Découvrir mon métier » en doublon avec la navigation est retiré. Dans galerie-complete.html, le titre est rapproché du bandeau, la consigne redondante sur la pause est supprimée et le lien contact est déplacé après les deux carrousels. La vue plein écran suspend les minuteurs sans modifier l’état de lecture ; à la fermeture, seuls les carrousels qui avançaient reprennent automatiquement. La pause manuelle et la préférence de réduction des animations restent respectées. V49 reste locale et non publiée.
## V50 — resserrer le haut de la galerie et ralentir les photos

V50 est une copie de V49 ; V49 reste intacte. Sur galerie-complete.html, l’espace entre le titre, le sous-titre et le premier carrousel est réduit. Les deux séries affichent chaque photo pendant 3 secondes au lieu de 1,5. V50 reste locale et non publiée.
## V51 — resserrer et harmoniser les galeries

V51 est une copie de V50 ; V50 reste intacte. Sur galerie-complete.html, la phrase sous le titre est retirée, le premier carrousel remonte et l’espace entre les deux séries est réduit. Les paragraphes suivent la diagonale des photos sur ordinateur ; sur tablette et téléphone, le texte reste aligné simplement. Les boutons gris à texte sombre du site reçoivent un relief biseauté, tandis que les boutons noirs du menu restent noirs. Les deux carrousels conservent leur rythme de 3 secondes par photo. V51 reste locale et non publiée.

## V52 — navigation fixe sans liens tronqués

V52 reprend V51 dans un nouveau dossier Windows. Quand la barre fixe ne peut plus afficher tous les liens, elle conserve le logo et propose un menu burger donnant accès à toutes les pages. Le menu horizontal reste utilisé sur grand écran. Le comportement téléphone existant est conservé. V51 reste intacte ; le site reste local et non publié.


## V53 — le header suit le défilement normal

V53 reprend V52 dans un nouveau dossier Windows. La fixation automatique du header au défilement est retirée ; le bandeau garde son style et sa place habituels dans la page. Le menu burger sur téléphone reste disponible. V52 reste intacte ; le site reste local et non publié.

## V54 — galerie alignée sur les références

V54 reprend V53 dans un nouveau dossier Windows. Dans « Mon métier », les paragraphes reprennent une typographie serif et une teinte brun rouge. À largeur intermédiaire, ils restent alignés à gauche, sans espacement forcé autour de la diagonale, et les marges de texte diminuent. Le texte suit la diagonale sur grand écran. Le header reste non fixe au défilement. V53 reste intacte ; le site reste local et non publié.

## V55 — référencement

V55 ajoute l’icône de Monsieur Clou dans les onglets du navigateur, les métadonnées Open Graph et les descriptions adaptées aux pages principales. Les pages Cuisine et Salle de bains nomment explicitement la pose de mobilier et la douche à l’italienne. `robots.txt` autorise OAI-SearchBot et bloque GPTBot ; `sitemap.xml` répertorie les 15 pages indexables et exclut `chantier.html`, qui porte déjà `noindex`. `llms.txt` offre un sommaire expérimental pour les assistants. Le détail du ciblage et la marche à suivre pour Search Console figurent dans `REFERENCEMENT-SEO.md`.

Le domaine `www.cloucompany.com` reste à confirmer et renvoyait une erreur 404 lors de la préparation. V55 est locale : aucun sitemap n’a été envoyé et aucune demande d’indexation Google n’a été faite.