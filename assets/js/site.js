document.addEventListener("DOMContentLoaded", () => {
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
    const menuBackdrop = document.createElement("button");
    menuBackdrop.className = "mobile-menu-backdrop";
    menuBackdrop.type = "button";
    menuBackdrop.tabIndex = -1;
    menuBackdrop.setAttribute("aria-label", "Fermer le menu");
    primaryNav.before(menuBackdrop);

    const isMobileDrawer = () => window.matchMedia("(max-width: 760px)").matches;
    const setMenuOpen = (isOpen, restoreFocus = false) => {
      menuButton.setAttribute("aria-expanded", String(isOpen));
      menuButton.setAttribute("aria-label", isOpen ? "Fermer le menu" : "Ouvrir le menu");
      primaryNav.classList.toggle("is-open", isOpen);
      const drawerIsOpen = isOpen && isMobileDrawer();
      document.body.classList.toggle("mobile-menu-open", drawerIsOpen);
      menuBackdrop.classList.toggle("is-open", drawerIsOpen);
      if (restoreFocus) menuButton.focus();
    };

    menuButton.addEventListener("click", () => {
      setMenuOpen(menuButton.getAttribute("aria-expanded") !== "true");
    });
    menuBackdrop.addEventListener("click", () => setMenuOpen(false, true));
    primaryNav.addEventListener("click", (event) => {
      if (event.target.closest("a")) setMenuOpen(false);
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
        setMenuOpen(false, true);
      }
    });
    window.addEventListener("resize", () => {
      if (!isMobileDrawer() && document.body.classList.contains("mobile-menu-open")) {
        setMenuOpen(false);
      }
    });
  }
  document.querySelectorAll("[data-year]").forEach((element) => {
    element.textContent = String(new Date().getFullYear());
  });

  const progressionDialog = document.querySelector("[data-progress-dialog]");
  if (progressionDialog) {
    const modalTitle = progressionDialog.querySelector("[data-progress-modal-title]");
    const modalImage = progressionDialog.querySelector("[data-progress-modal-image]");
    const modalFrame = progressionDialog.querySelector('.progression-carousel__frame');
    const modalCaption = progressionDialog.querySelector("[data-progress-modal-caption]");
    const modalCount = progressionDialog.querySelector("[data-progress-modal-count]");
    const previousButton = progressionDialog.querySelector("[data-progress-previous]");
    const nextButton = progressionDialog.querySelector("[data-progress-next]");
    const closeButton = progressionDialog.querySelector("[data-progress-close]");
    const fullscreenButton = progressionDialog.querySelector("[data-progress-fullscreen]");
    const progressionGalleries = {
      "sdb-01": [
        { src: "assets/images/progression/progression-sdb-01-poster.jpg", alt: "Salle de bains en chantier, murs ouverts et sol déposé.", orientation: "portrait", caption: "Avant travaux" },
        { src: "assets/images/progression/carousel/progression-sdb-01-02.webp", alt: "Murs préparés et sol nivelé avant les finitions.", caption: "Préparation des supports" },
        { src: "assets/images/progression/carousel/progression-sdb-01-03.webp", alt: "Carrelage mural posé en cours de chantier.", orientation: "portrait", caption: "Pose du carrelage mural" },
        { src: "assets/images/progression/carousel/progression-sdb-01-04.webp", alt: "Douche carrelée avant la pose du vitrage.", orientation: "portrait", caption: "Douche en cours" },
        { src: "assets/images/progression/carousel/progression-sdb-01-05.webp", alt: "Paroi vitrée et receveur de douche installés.", orientation: "portrait", caption: "Paroi et receveur posés" },
        { src: "assets/images/progression/carousel/progression-sdb-01-06.webp", alt: "Salle de bains achevée avec meuble vasque et douche.", orientation: "portrait", caption: "Pièce équipée" }
      ],
      "sdb-02": [
        { src: "assets/images/progression/progression-sdb-02-poster.jpg", alt: "Salle de bains à Pessac avant rénovation, baignoire déposée.", orientation: "portrait", caption: "Avant travaux" },
        { src: "assets/images/progression/carousel/progression-sdb-02-02.webp", alt: "Douche en préparation et sol à effet bois en cours de pose.", caption: "Préparation du sol" },
        { src: "assets/images/progression/carousel/progression-sdb-02-03.webp", alt: "Sol à effet bois posé dans la salle de bains.", orientation: "portrait", caption: "Pose du sol" },
        { src: "assets/images/progression/carousel/progression-sdb-02-04.webp", alt: "Détail des finitions du sol à effet bois.", orientation: "portrait", caption: "Finitions du sol" },
        { src: "assets/images/progression/carousel/progression-sdb-02-05.webp", alt: "Douche et meuble vasque installés.", orientation: "portrait", caption: "Douche et vasque posées" },
        { src: "assets/images/progression/carousel/progression-sdb-02-06.webp", alt: "Vue complète de la salle de bains équipée.", orientation: "portrait", caption: "Vue complète" }
      ],
      "sdb-03": [
        { src: "assets/images/progression/progression-sdb-03-poster.jpg", alt: "Salle de bains en tons minéraux avant rénovation.", orientation: "portrait", caption: "Avant travaux" },
        { src: "assets/images/progression/carousel/progression-sdb-03-02.webp", alt: "Cloisons ouvertes et réseaux préparés.", orientation: "portrait", caption: "Préparation des cloisons" },
        { src: "assets/images/progression/carousel/progression-sdb-03-03.webp", alt: "Carrelage posé sur les murs de la douche.", orientation: "portrait", caption: "Pose du carrelage" },
        { src: "assets/images/progression/carousel/progression-sdb-03-04.webp", alt: "Receveur et arrivées installés avant les finitions.", caption: "Installation de la douche" },
        { src: "assets/images/progression/carousel/progression-sdb-03-05.webp", alt: "Douche et meuble vasque dans les tons minéraux.", orientation: "portrait", caption: "Finitions minérales" },
        { src: "assets/images/progression/carousel/progression-sdb-03-06.webp", alt: "Vue complète de la salle de bains achevée.", orientation: "portrait", caption: "Pièce équipée" }
      ]
    };
    let activeSlides = [];
    let activeSlideIndex = 0;
    let lastProgressTrigger = null;

    const showProgressSlide = (index) => {
      if (!activeSlides.length) return;
      activeSlideIndex = (index + activeSlides.length) % activeSlides.length;
      const slide = activeSlides[activeSlideIndex];
      modalImage.src = slide.src;
      modalImage.alt = slide.alt;
      modalFrame.classList.toggle('is-portrait', slide.orientation === 'portrait');
      modalCaption.textContent = slide.caption;
      modalCount.textContent = String(activeSlideIndex + 1) + " / " + String(activeSlides.length);
    };

    document.querySelectorAll("[data-progress-open]").forEach((trigger) => {
      trigger.addEventListener("click", () => {
        const slides = progressionGalleries[trigger.dataset.progressOpen];
        const card = trigger.closest("[data-progress-card]");
        const heading = card && card.querySelector("h3");
        if (!slides || !heading) return;
        activeSlides = slides;
        lastProgressTrigger = trigger;
        modalTitle.textContent = heading.textContent.trim();
        showProgressSlide(0);
        progressionDialog.showModal();
      });
    });

    previousButton.addEventListener("click", () => showProgressSlide(activeSlideIndex - 1));
    nextButton.addEventListener("click", () => showProgressSlide(activeSlideIndex + 1));
    const syncFullscreenButton = () => {
      const isFullscreen = document.fullscreenElement === progressionDialog || progressionDialog.classList.contains("is-fullscreen");
      fullscreenButton.setAttribute("aria-pressed", String(isFullscreen));
      fullscreenButton.setAttribute("aria-label", isFullscreen ? "Quitter le plein écran" : "Afficher en plein écran");
      fullscreenButton.textContent = isFullscreen ? "Quitter" : "Plein écran";
    };

    const closeProgressionDialog = () => {
      if (document.fullscreenElement === progressionDialog && document.exitFullscreen) {
        document.exitFullscreen().catch(() => {}).finally(() => progressionDialog.close());
        return;
      }
      progressionDialog.close();
    };

    fullscreenButton.addEventListener("click", async () => {
      const nativeFullscreen = document.fullscreenElement === progressionDialog;
      const cssFullscreen = progressionDialog.classList.contains("is-fullscreen");
      if (nativeFullscreen) {
        await document.exitFullscreen().catch(() => {});
      } else if (cssFullscreen) {
        progressionDialog.classList.remove("is-fullscreen");
      } else if (typeof progressionDialog.requestFullscreen === "function") {
        try {
          await progressionDialog.requestFullscreen();
        } catch {
          progressionDialog.classList.add("is-fullscreen");
        }
      } else {
        progressionDialog.classList.add("is-fullscreen");
      }
      syncFullscreenButton();
    });

    document.addEventListener("fullscreenchange", () => {
      if (document.fullscreenElement !== progressionDialog && !document.fullscreenElement) {
        progressionDialog.classList.remove("is-fullscreen");
      }
      syncFullscreenButton();
    });

    closeButton.addEventListener("click", closeProgressionDialog);
    progressionDialog.addEventListener("click", (event) => {
      if (event.target === progressionDialog) closeProgressionDialog();
    });
    progressionDialog.addEventListener("close", () => {
      if (document.fullscreenElement === progressionDialog && document.exitFullscreen) {
        document.exitFullscreen().catch(() => {});
      }
      progressionDialog.classList.remove("is-fullscreen");
      syncFullscreenButton();
      if (lastProgressTrigger) lastProgressTrigger.focus();
    });
    progressionDialog.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        showProgressSlide(activeSlideIndex - 1);
      } else if (event.key === "ArrowRight") {
        event.preventDefault();
        showProgressSlide(activeSlideIndex + 1);
      }
    });
  }
});

