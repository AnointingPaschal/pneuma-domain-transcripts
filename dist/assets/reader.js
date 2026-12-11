/* Message page: reading progress, section spy, text size + typeface,
   find-in-transcript with highlighting, paragraph links, select-to-quote. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const doc = document.documentElement;
  const P = window.Pneuma || { toast() {}, copy() {}, share() {} };
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const transcript = $("#transcript");

  /* ---------- progress ---------- */
  const bar = $("#progress"), meter = $("#meter"), block = $("#transcript-block");
  function onScroll() {
    const max = doc.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`;
    if (meter && block) {
      const r = block.getBoundingClientRect();
      const p = (innerHeight * 0.35 - r.top) / Math.max(1, r.height);
      meter.style.transform = `scaleX(${Math.max(0, Math.min(1, p))})`;
    }
  }
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  onScroll();

  /* ---------- table of contents spy ---------- */
  const links = [...document.querySelectorAll("[data-toc]")];
  const targets = links.map((a) => document.getElementById(a.dataset.toc)).filter(Boolean);
  if ("IntersectionObserver" in window && targets.length) {
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (en.isIntersecting) links.forEach((a) => a.classList.toggle("on", a.dataset.toc === en.target.id));
    }), { rootMargin: "-20% 0px -65% 0px" });
    targets.forEach((t) => io.observe(t));
  }

  /* ---------- text size + typeface ---------- */
  const KEY = "pneuma-read-size", FONT = "pneuma-read-font", MIN = 16, MAX = 30;
  let size = parseInt(store.get(KEY) || "20", 10);
  if (!(size >= MIN && size <= MAX)) size = 20;
  const apply = () => doc.style.setProperty("--read-size", size + "px");
  apply();
  document.querySelectorAll("[data-size]").forEach((b) => b.addEventListener("click", () => {
    size = Math.max(MIN, Math.min(MAX, size + (b.dataset.size === "up" ? 2 : -2)));
    store.set(KEY, size); apply();
  }));
  const ff = $("[data-font]");
  const setFont = (sans) => { if (transcript) transcript.classList.toggle("sans", sans); if (ff) ff.setAttribute("aria-pressed", sans); };
  setFont(store.get(FONT) === "sans");
  if (ff) ff.addEventListener("click", () => { const s = !transcript.classList.contains("sans"); setFont(s); store.set(FONT, s ? "sans" : "serif"); });

  if (!transcript) return;
  const paras = [...transcript.querySelectorAll("p")];

  /* ---------- paragraph links ---------- */
  const flash = (el) => { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); };
  transcript.addEventListener("click", (e) => {
    const b = e.target.closest(".panchor"); if (!b) return;
    const id = b.dataset.anchor;
    history.replaceState(null, "", "#" + id);
    P.copy(location.href, "Link to this paragraph copied");
    flash(document.getElementById(id));
  });
  if (/^#p\d+$/.test(location.hash)) {
    const el = document.getElementById(location.hash.slice(1));
    if (el) setTimeout(() => { el.scrollIntoView({ block: "center" }); flash(el); }, 350);
  }

  /* ---------- find in transcript ---------- */
  const findIn = $("#find"), findN = $("#find-n"), prevB = $("#find-prev"), nextB = $("#find-next");
  const orig = paras.map((p) => p.firstChild.textContent);
  const anchors = paras.map((p) => p.querySelector(".panchor"));
  let hits = [], cur = -1, timer = 0;
  const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

  function clearMarks() {
    paras.forEach((p, i) => { if (p.querySelector("mark")) p.replaceChildren(document.createTextNode(orig[i]), anchors[i]); });
    hits = []; cur = -1;
  }
  function run() {
    clearMarks();
    const q = findIn.value.trim();
    if (q.length < 2) { findN.textContent = ""; return; }
    const re = new RegExp("(" + reEsc(q) + ")", "gi");
    paras.forEach((p, i) => {
      if (!re.test(orig[i])) return;
      re.lastIndex = 0;
      const nodes = orig[i].split(re).map((part, k) => {
        if (k % 2) { const m = document.createElement("mark"); m.textContent = part; return m; }
        return document.createTextNode(part);
      });
      p.replaceChildren(...nodes, anchors[i]);
    });
    hits = [...transcript.querySelectorAll("mark")];
    findN.textContent = hits.length ? "" : "0 found";
    if (hits.length) go(0);
  }
  function go(n) {
    if (!hits.length) return;
    if (cur > -1 && hits[cur]) hits[cur].classList.remove("cur");
    cur = (n + hits.length) % hits.length;
    hits[cur].classList.add("cur");
    hits[cur].scrollIntoView({ block: "center", behavior: reduced ? "auto" : "smooth" });
    findN.textContent = `${cur + 1} / ${hits.length}`;
  }
  if (findIn) {
    findIn.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(run, 140); });
    findIn.addEventListener("keydown", (e) => {
      if (e.key === "Enter") { e.preventDefault(); go(cur + (e.shiftKey ? -1 : 1)); }
      if (e.key === "Escape") { findIn.value = ""; run(); findIn.blur(); }
    });
    prevB.addEventListener("click", () => go(cur - 1));
    nextB.addEventListener("click", () => go(cur + 1));
  }

  /* ---------- select-to-quote ---------- */
  const speaker = (($(".dh .meta span") || {}).textContent || "Apostle Borngreat Clement").trim();
  const title = (($(".dtitle") || {}).textContent || document.title).trim();
  let bar2 = null;
  const hideBar = () => { if (bar2) { bar2.remove(); bar2 = null; } };
  function showBar() {
    const sel = getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) return hideBar();
    const text = sel.toString().replace(/\s+/g, " ").trim();
    const node = sel.anchorNode && (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement);
    if (text.length < 8 || text.length > 700 || !node || !transcript.contains(node)) return hideBar();
    const r = sel.getRangeAt(0).getBoundingClientRect();
    hideBar();
    bar2 = document.createElement("div");
    bar2.className = "selbar";
    bar2.innerHTML = `<button type="button" data-q="copy"><svg class="icon" aria-hidden="true"><use href="#i-copy"/></svg>Copy quote</button>` + (navigator.share ? `<button type="button" data-q="share"><svg class="icon" aria-hidden="true"><use href="#i-share"/></svg>Share</button>` : "");
    bar2.style.left = Math.max(110, Math.min(innerWidth - 110, r.left + r.width / 2)) + scrollX + "px";
    bar2.style.top = Math.max(70, r.top) + scrollY - 10 + "px";
    bar2.addEventListener("mousedown", (e) => e.preventDefault());
    bar2.addEventListener("click", (e) => {
      const b = e.target.closest("button"); if (!b) return;
      const url = location.href.split("#")[0];
      const full = `“${text}” — ${speaker}, ${title}\n${url}`;
      if (b.dataset.q === "share") P.share({ title, text: `“${text}” — ${speaker}`, url });
      else P.copy(full, "Quote copied");
      hideBar(); getSelection().removeAllRanges();
    });
    document.body.appendChild(bar2);
  }
  let selT = 0;
  document.addEventListener("selectionchange", () => { clearTimeout(selT); selT = setTimeout(showBar, 220); });
  addEventListener("scroll", hideBar, { passive: true });

  /* ---------- keyboard: [ previous message, ] next message ---------- */
  addEventListener("keydown", (e) => {
    const t = document.activeElement;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) || e.ctrlKey || e.metaKey || e.altKey) return;
    if (!document.getElementById("cmd").hidden) return;
    const a = e.key === "[" ? $(".pn a:not(.next)") : e.key === "]" ? $(".pn a.next") : null;
    if (a) location.href = a.getAttribute("href");
  });
})();
