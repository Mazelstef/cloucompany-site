document.addEventListener("DOMContentLoaded", () => {
  const makeSlides = (prefix, captions) =>
    captions.map((caption, index) => ({
      src: `assets/images/galerie-integrale/${prefix}-${index + 1}.webp`,
      alt: caption,
      caption
    }));

  const collections = {
    chantier: [
      ...makeSlides("ChantierCuisine", [
        "Cuisine claire avec îlot central",
        "Îlot central et rangements intégrés",
        "Îlot blanc au plan sombre",
        "Cuisine linéaire aux tons clairs",
        "Espace repas ouvert sur la cuisine",
        "Cuisine blanche et crédence bois",
        "Îlot gris dans une cuisine blanche",
        "Îlot avec retour repas en bois",
        "Cuisine avec électroménager intégré"
      ]),
      ...makeSlides("ChantierPlaterie", [
        "Verrière intérieure sur muret",
        "Verrière et séparation vitrée",
        "Rangements de buanderie intégrés",
        "Ossature métallique avant cloison",
        "Faux plafond et suspension lumineuse",
        "Finitions sous charpente apparente",
        "Plafond à relief et suspension"
      ]),
      ...makeSlides("ChantierSanitaire", [
        "Douche et WC au style atelier",
        "Meuble vasque face à la douche",
        "WC dans une alcôve carrelée",
        "Meuble vasque et douche vitrée",
        "Paroi vitrée dans la douche",
        "Sèche-serviettes mural",
        "Niche murale dans le carrelage",
        "Baignoire et douche dans la même pièce",
        "Douche avec mur décoratif",
        "Double vasque sur plan sombre"
      ])
    ],
    conception: [
      ...makeSlides("Maquette3D", [
        "Douche et meuble vasque en vue 3D",
        "Vue en plan de la salle de bains",
        "Salle de bains avec espace buanderie",
        "Douche et rangements en perspective",
        "Agencement de salle de bains en 3D",
        "Plan 3D avec baignoire",
        "Cuisine aménagée en 3D",
        "Cuisine équipée en perspective",
        "Cuisine avec îlot et coin repas"
      ]),
      ...makeSlides("PlanArchi", [
        "Relevé coté d’une surface à aménager",
        "Plan des réseaux et des équipements",
        "Plan de doublage des cloisons",
        "Implantation de la douche et du receveur",
        "Plan de masse et volume du projet",
        "Plan d’aménagement intérieur et terrasse",
        "Plan coté d’une salle de bains"
      ])
    ]
  };

  const lightbox = document.querySelector("[data-work-lightbox]");
  const lightboxImage = lightbox?.querySelector("[data-work-lightbox-image]");
  const lightboxCaption = lightbox?.querySelector("[data-work-lightbox-caption]");
  const lightboxClose = lightbox?.querySelector("[data-work-lightbox-close]");
  let lightboxTrigger = null;
  const carouselPlaybackControllers = [];

  const closeLightbox = () => {
    if (!lightbox?.open) return;
    lightbox.close();
  };

  if (lightbox && lightboxImage && lightboxCaption && lightboxClose) {
    let nativeFullscreenActive = false;
    lightboxClose.addEventListener("click", closeLightbox);
    lightbox.addEventListener("click", (event) => {
      if (event.target === lightbox) closeLightbox();
    });
    lightbox.addEventListener("close", () => {
      if (document.fullscreenElement === lightbox && document.exitFullscreen) {
        document.exitFullscreen().catch(() => {});
      }
      nativeFullscreenActive = false;
      if (lightboxTrigger) {
        lightboxTrigger.focus();
        lightboxTrigger = null;
      }
      carouselPlaybackControllers.forEach(({ resume }) => resume());
    });
    document.addEventListener("fullscreenchange", () => {
      if (document.fullscreenElement === lightbox) {
        nativeFullscreenActive = true;
      } else if (nativeFullscreenActive) {
        nativeFullscreenActive = false;
        if (lightbox.open) lightbox.close();
      }
    });
  }

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const slideDuration = 3000;

  document.querySelectorAll("[data-work-carousel]").forEach((carousel, carouselIndex) => {
    const slides = collections[carousel.dataset.workCarousel];
    const image = carousel.querySelector("[data-work-image]");
    const caption = carousel.querySelector("[data-work-caption]");
    const count = carousel.querySelector("[data-work-count]");
    const previous = carousel.querySelector("[data-work-previous]");
    const next = carousel.querySelector("[data-work-next]");
    const toggle = carousel.querySelector("[data-work-toggle]");
    const toggleIcon = carousel.querySelector("[data-work-toggle-icon]");
    const openFullscreen = carousel.querySelector("[data-work-open-fullscreen]");
    const media = image?.closest(".compass-carousel__media");

    if (!slides?.length || !image || !caption || !count || !previous || !next || !toggle || !toggleIcon || !openFullscreen || !media) return;

    let activeIndex = 0;
    let isPaused = reducedMotion;
    let firstTimeout = null;
    let intervalId = null;

    const updatePlaybackControl = () => {
      toggle.setAttribute("aria-pressed", String(isPaused));
      toggle.setAttribute("aria-label", `${isPaused ? "Reprendre" : "Mettre en pause"} le carrousel ${carouselIndex === 0 ? "nord-ouest" : "sud-est"}`);
      toggleIcon.textContent = isPaused ? "▶" : "Ⅱ";
    };

    const stopAutoplay = () => {
      window.clearTimeout(firstTimeout);
      window.clearInterval(intervalId);
      firstTimeout = null;
      intervalId = null;
    };

    const updateImageOrientation = () => {
      media.classList.toggle("is-portrait", image.naturalHeight > image.naturalWidth * 1.2);
    };
    image.addEventListener("load", updateImageOrientation);
    if (image.complete && image.naturalWidth) updateImageOrientation();

    const showSlide = (index) => {
      activeIndex = (index + slides.length) % slides.length;
      const slide = slides[activeIndex];
      const nextSource = new URL(slide.src, document.baseURI).href;
      if (image.src !== nextSource) {
        image.classList.add("is-changing");
        image.addEventListener("load", () => image.classList.remove("is-changing"), { once: true });
        image.src = slide.src;
      }
      image.alt = slide.alt;
      caption.textContent = slide.caption;
      count.textContent = `${activeIndex + 1} / ${slides.length}`;
      openFullscreen.setAttribute("aria-label", `Figer et afficher en plein écran : ${slide.alt}`);

      const upcoming = new Image();
      upcoming.src = slides[(activeIndex + 1) % slides.length].src;
    };

    const startAutoplay = (delay = slideDuration) => {
      stopAutoplay();
      if (isPaused || document.hidden || lightbox?.open || slides.length < 2) return;

      firstTimeout = window.setTimeout(() => {
        firstTimeout = null;
        if (isPaused || document.hidden || lightbox?.open) return;
        showSlide(activeIndex + 1);
        intervalId = window.setInterval(() => {
          if (!isPaused && !document.hidden && !lightbox?.open) showSlide(activeIndex + 1);
        }, slideDuration);
      }, delay);
    };

    carouselPlaybackControllers.push({
      suspend: stopAutoplay,
      resume: () => {
        if (!isPaused) startAutoplay();
      }
    });

    const pauseAutoplay = () => {
      isPaused = true;
      stopAutoplay();
      updatePlaybackControl();
    };

    previous.addEventListener("click", () => {
      pauseAutoplay();
      showSlide(activeIndex - 1);
    });
    next.addEventListener("click", () => {
      pauseAutoplay();
      showSlide(activeIndex + 1);
    });
    toggle.addEventListener("click", () => {
      isPaused = !isPaused;
      updatePlaybackControl();
      if (isPaused) stopAutoplay();
      else startAutoplay();
    });
    carousel.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        pauseAutoplay();
        showSlide(activeIndex - 1);
      } else if (event.key === "ArrowRight") {
        event.preventDefault();
        pauseAutoplay();
        showSlide(activeIndex + 1);
      }
    });

    openFullscreen.addEventListener("click", async () => {
      if (!lightbox || !lightboxImage || !lightboxCaption) return;
      carouselPlaybackControllers.forEach(({ suspend }) => suspend());
      lightboxTrigger = openFullscreen;
      lightboxImage.src = image.currentSrc || image.src;
      lightboxImage.alt = image.alt;
      lightboxCaption.textContent = caption.textContent;
      if (!lightbox.open) lightbox.showModal();
      if (typeof lightbox.requestFullscreen === "function") {
        try {
          await lightbox.requestFullscreen();
        } catch {
          // The viewport-sized dialog remains available when native fullscreen is denied.
        }
      }
    });

    document.addEventListener("visibilitychange", () => {
      if (document.hidden) stopAutoplay();
      else startAutoplay();
    });

    showSlide(0);
    updatePlaybackControl();
    startAutoplay(slideDuration + carouselIndex * 350);
  });
});
