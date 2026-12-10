/* Message page: reading progress, section highlighting, text size. */
(() => {
  const bar = document.getElementById("progress");
  const reader = document.getElementById("transcript-block");
  const links = [...document.querySelectorAll("[data-toc]")];
  const doc = document.documentElement;

  function onScroll() {
    const max = doc.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`;
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const targets = links.map((a) => document.getElementById(a.dataset.toc)).filter(Boolean);
  if ("IntersectionObserver" in window && targets.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        links.forEach((a) => a.classList.toggle("on", a.dataset.toc === en.target.id));
      });
    }, { rootMargin: "-20% 0px -65% 0px" });
    targets.forEach((t) => io.observe(t));
  }

  const KEY = "pneuma-read-size", MIN = 16, MAX = 28;
  let size = parseInt(localStorage.getItem(KEY) || "20", 10);
  const apply = () => doc.style.setProperty("--read-size", size + "px");
  apply();
  document.querySelectorAll("[data-size]").forEach((b) => b.addEventListener("click", () => {
    const d = b.dataset.size;
    size = d === "reset" ? 20 : Math.max(MIN, Math.min(MAX, size + (d === "up" ? 2 : -2)));
    localStorage.setItem(KEY, size); apply();
    if (reader) reader.scrollIntoView({ block: "nearest" });
  }));

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => { entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }); }, { threshold: .08 });
    document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
  } else { document.querySelectorAll(".reveal").forEach((el) => el.classList.add("in")); }
})();
