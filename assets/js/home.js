document.addEventListener("DOMContentLoaded", () => {
  const video = document.querySelector("[data-intro-video]");
  const visual = document.querySelector(".masthead__visual");
  if (!video || !visual) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  const sources = {
    mobile: "assets/video/intro-mobile.mp4",
    tablet: "assets/video/intro-tablette.mp4",
    desktop: "assets/video/intro-pc.mp4"
  };
  const screenClass = () => {
    if (window.matchMedia("(max-width: 600px)").matches) return "mobile";
    if (window.matchMedia("(max-width: 1024px)").matches) return "tablet";
    return "desktop";
  };

  const source = sources[screenClass()];
  video.src = source;
  let finishTimer;
  const finishIntro = () => {
    window.clearTimeout(finishTimer);
    video.pause();
    video.currentTime = 0;
    visual.classList.remove("is-playing");
  };
  video.addEventListener("playing", () => {
    visual.classList.add("is-playing");
    finishTimer = window.setTimeout(finishIntro, 6000);
  }, { once: true });
  video.addEventListener("ended", finishIntro, { once: true });
  video.addEventListener("error", () => visual.classList.remove("is-playing"), { once: true });

  const playIntro = () => {
    const result = video.play();
    if (result && typeof result.catch === "function") {
      result.catch(() => visual.classList.remove("is-playing"));
    }
  };
  video.addEventListener("loadeddata", playIntro, { once: true });
  video.load();
});
