/* Visual polish only: cursor spotlight on cards + header shadow on scroll. */
(() => {
  const hd = document.querySelector(".hd");
  const onScroll = () => hd && hd.classList.toggle("scrolled", window.scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (!matchMedia("(hover:hover)").matches) return;
  const SEL = ".post,.series-card,.qa-card,.sc,.pn a,.series-panel";
  let raf = 0;
  document.addEventListener("pointermove", (e) => {
    const el = e.target.closest && e.target.closest(SEL);
    if (!el) return;
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(() => {
      const r = el.getBoundingClientRect();
      el.style.setProperty("--mx", e.clientX - r.left + "px");
      el.style.setProperty("--my", e.clientY - r.top + "px");
    });
  }, { passive: true });
})();
