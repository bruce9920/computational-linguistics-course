(() => {
  const hero = document.querySelector("[data-cl-home-syntax]");
  const replay = hero?.querySelector("[data-cl-syntax-replay]");
  if (!replay || !window.matchMedia) return;

  const motion = window.matchMedia("(min-width: 850px) and (prefers-reduced-motion: no-preference)");
  function play() {
    if (!motion.matches) return;
    hero.classList.remove("cl-syntax-playing");
    void hero.offsetWidth;
    hero.classList.add("cl-syntax-playing");
  }
  replay.hidden = false;
  replay.addEventListener("click", play);
  play();
})();
