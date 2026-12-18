/* Message page: reading progress, section spy, text size + typeface,
   find-in-text with highlighting, paragraph links, select-to-quote. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const doc = document.documentElement;
  const P = window.Pneuma || { toast() {}, copy() {}, share() {} };
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* Prepared Transcript (default) / Raw Transcript toggle: prose is
     the version currently shown; find + text size act on that version. */
  const prosePrepared = $("#prose-prepared"), proseFull = $("#prose");
  let prose = prosePrepared || proseFull;

  /* ---------- progress ---------- */
  const bar = $("#progress"), meter = $("#meter"), block = $("#msg-body");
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
  const KEY = "pneuma-read-size", FONT = "pneuma-read-font", MIN = 11, MAX = 24;
  /* Default reduced one step (15px -> 13px, 2026-12-18). A size saved
     under the old default is shifted down the same one step once, so
     the smaller default is actually seen; A-/A+ still adjust after. */
  let size = parseInt(store.get(KEY) || "13", 10);
  if (!(size >= MIN && size <= MAX)) size = 13;
  if (store.get(KEY) && !store.get(KEY + "-v2")) { size = Math.max(MIN, size - 2); store.set(KEY, size); }
  store.set(KEY + "-v2", "1");
  const apply = () => doc.style.setProperty("--read-size", size + "px");
  apply();
  document.querySelectorAll("[data-size]").forEach((b) => b.addEventListener("click", () => {
    size = Math.max(MIN, Math.min(MAX, size + (b.dataset.size === "up" ? 2 : -2)));
    store.set(KEY, size); apply();
  }));
  const ff = $("[data-font]");
  const setFont = (sans) => { [prosePrepared, proseFull].forEach((el) => { if (el) el.classList.toggle("sans", sans); }); if (ff) ff.setAttribute("aria-pressed", sans); };
  setFont(store.get(FONT) === "sans");
  if (ff) ff.addEventListener("click", () => { const s = !(prose && prose.classList.contains("sans")); setFont(s); store.set(FONT, s ? "sans" : "serif"); });

  if (!prose) return;
  let paras = [], orig = [], origHtml = [], anchors = [];
  function bindProse() {
    /* Both views: plain paragraphs (Raw Transcript) and the
       Prepared Transcript's headings, numbered points, verse blocks and
       paragraphs. Original HTML is kept so find-highlighting can be
       undone without losing bold/italic/verse styling. */
    paras = [...prose.querySelectorAll("p, h3, h4, blockquote")];
    anchors = paras.map((p) => p.querySelector(".panchor"));
    orig = paras.map((p) => {
      const c = p.cloneNode(true);
      const a = c.querySelector(".panchor"); if (a) a.remove();
      return c.textContent.replace(/\s+/g, " ").trim();
    });
    origHtml = paras.map((p) => {
      const c = p.cloneNode(true);
      const a = c.querySelector(".panchor"); if (a) a.remove();
      return c.innerHTML;
    });
  }
  bindProse();
  const viewBtns = [...document.querySelectorAll("[data-view-msg]")];
  /* Sliding pill: the thumb glides to the active tab (reader.js
     measures it, so it fits either label and the phone layout). */
  const viewToggle = $(".view-toggle"), viewThumb = $(".view-toggle-thumb");
  function moveThumb() {
    if (!viewToggle || !viewThumb) return;
    const active = viewBtns.find((b) => b.getAttribute("aria-pressed") === "true");
    if (!active) return;
    viewThumb.style.width = active.offsetWidth + "px";
    viewThumb.style.transform = `translateX(${active.offsetLeft}px)`;
    viewToggle.classList.add("ready");
  }
  if (viewToggle && viewBtns.length) {
    moveThumb();
    addEventListener("resize", moveThumb);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(moveThumb);
    /* Attention hint once per session: a gentle pulse + shine sweep
       across the inactive tab, so the switch is obvious without
       nagging on every page. Skipped for reduced motion. */
    let hinted = false;
    try { hinted = sessionStorage.getItem("pneuma-toggle-hint") === "1"; } catch {}
    if (!hinted && !reduced) {
      try { sessionStorage.setItem("pneuma-toggle-hint", "1"); } catch {}
      setTimeout(() => {
        viewToggle.classList.add("hint");
        setTimeout(() => viewToggle.classList.remove("hint"), 2900);
      }, 650);
    }
  }
  function switchView(which, skipFind) {
    if (!prosePrepared || !proseFull) return;
    const prepared = which !== "full";
    if (!skipFind) clearMarks();
    prosePrepared.hidden = !prepared;
    proseFull.hidden = prepared;
    prose = prepared ? prosePrepared : proseFull;
    viewBtns.forEach((b) => b.setAttribute("aria-pressed", (b.dataset.viewMsg === "prepared") === prepared ? "true" : "false"));
    const label = prepared ? "Prepared Transcript" : "Raw Transcript";
    const h = $("#msg-heading"); if (h) h.textContent = label;
    const tocLabel = $("#toc-msg-label"); if (tocLabel) tocLabel.textContent = label;
    const note = $("#view-note");
    if (note) note.textContent = prepared
      ? "The complete sermon prepared for teaching. Switch to the Raw Transcript for the complete text exactly as preached."
      : "The complete text exactly as preached. Switch to the Prepared Transcript for the complete sermon prepared for teaching.";
    bindProse();
    moveThumb();
    if (!skipFind && !reduced) {
      prose.classList.remove("view-enter");
      void prose.offsetWidth;
      prose.classList.add("view-enter");
      prose.addEventListener("animationend", () => prose.classList.remove("view-enter"), { once: true });
    }
    if (viewToggle) viewToggle.classList.remove("hint");
    if (!skipFind) { const fi = $("#find"); if (fi && fi.value.trim().length >= 2) run(); else if (fi) { fi.value = fi.value; } }
    onScroll();
  }
  viewBtns.forEach((b) => b.addEventListener("click", () => switchView(b.dataset.viewMsg)));

  /* ---------- paragraph links ---------- */
  const flash = (el) => { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); };
  [prosePrepared, proseFull].filter(Boolean).forEach((el) => el.addEventListener("click", (e) => {
    const b = e.target.closest(".panchor"); if (!b) return;
    const id = b.dataset.anchor;
    history.replaceState(null, "", "#" + id);
    P.copy(location.href, "Link to this paragraph copied");
    flash(document.getElementById(id));
  }));
  if (/^#s?p\d+$/.test(location.hash)) {
    if (/^#p\d+$/.test(location.hash) && prosePrepared) switchView("full", true);
    const el = document.getElementById(location.hash.slice(1));
    if (el) setTimeout(() => { el.scrollIntoView({ block: "center" }); flash(el); }, 350);
  }

  /* ---------- find in text ---------- */
  const findIn = $("#find"), findN = $("#find-n"), prevB = $("#find-prev"), nextB = $("#find-next");
  let hits = [], cur = -1, timer = 0;
  const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

  function clearMarks() {
    paras.forEach((p, i) => {
      if (p.querySelector("mark")) {
        p.innerHTML = origHtml[i];
        if (anchors[i]) p.appendChild(anchors[i]);
      }
    });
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
      p.replaceChildren(...nodes);
      if (anchors[i]) p.appendChild(anchors[i]);
    });
    hits = [...prose.querySelectorAll("mark")];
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
    if (text.length < 8 || text.length > 700 || !node || !prose.contains(node)) return hideBar();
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
