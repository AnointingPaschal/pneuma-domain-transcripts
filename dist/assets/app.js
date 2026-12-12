/* Global behaviour, loaded on every page:
   header state, mobile menu, reveal-on-scroll, toast, copy/share helpers,
   and the Ctrl/Cmd+K full-text search palette (titles, summaries, notable
   points, scripture and key quotes — transcribed messages only). */
(() => {
  const doc = document.documentElement;
  const V = doc.dataset.v || "";
  const $ = (s, r = document) => r.querySelector(s);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const isTyping = (el) => el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));

  /* ---------- header ---------- */
  const hd = $(".hd");
  const onScroll = () => hd && hd.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const burger = $(".burger"), mnav = $("#mnav");
  if (burger && mnav) {
    const set = (open) => { mnav.hidden = !open; burger.setAttribute("aria-expanded", String(open)); burger.classList.toggle("open", open); };
    burger.addEventListener("click", () => set(mnav.hidden));
    mnav.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
    addEventListener("keydown", (e) => { if (e.key === "Escape" && !mnav.hidden) set(false); });
  }

  /* ---------- reveal on scroll ---------- */
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduced) {
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
    }), { threshold: 0, rootMargin: "0px 0px -6% 0px" });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add("in"));

  /* ---------- toast ---------- */
  const toastEl = $("#toast");
  let toastT;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.innerHTML = `<svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>${esc(msg)}`;
    toastEl.classList.add("show");
    clearTimeout(toastT);
    toastT = setTimeout(() => toastEl.classList.remove("show"), 2200);
  }
  async function copy(text, msg = "Copied to clipboard") {
    try { await navigator.clipboard.writeText(text); }
    catch {
      const ta = document.createElement("textarea");
      ta.value = text; ta.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(ta);
      ta.select(); try { document.execCommand("copy"); } catch {} ta.remove();
    }
    toast(msg);
  }
  async function share(data) {
    if (navigator.share) { try { await navigator.share(data); return; } catch (e) { if (e && e.name === "AbortError") return; } }
    copy(data.url || location.href, "Link copied");
  }
  window.Pneuma = { toast, copy, share, esc };

  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-copy-text]");
    if (t) { copy(t.dataset.copyText.replace(/&mdash;/g, "—"), "Quote copied"); return; }
    if (e.target.closest("[data-copy-link]")) { copy(location.href.split("#")[0], "Link copied"); return; }
    if (e.target.closest("[data-share]")) share({ title: document.title, url: location.href.split("#")[0] });
  });

  /* ---------- command palette ---------- */
  const cmd = $("#cmd"), input = $("#cmd-q"), body = $("#cmd-body");
  if (!cmd || !input || !body) return;

  let docs = null, loading = null, active = 0, items = [], lastFocus = null;
  const load = () => {
    if (docs) return Promise.resolve(docs);
    if (!loading) loading = fetch(`/search.json?v=${V}`).then((r) => r.json()).then((j) => (docs = j.docs)).catch(() => (docs = []));
    return loading;
  };

  const tokens = (q) => q.toLowerCase().split(/\s+/).map((t) => t.replace(/[^\p{L}\p{N}':-]/gu, "")).filter(Boolean);
  const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const hl = (text, toks) => {
    if (!toks.length) return esc(text);
    const re = new RegExp("(" + [...toks].sort((a, b) => b.length - a.length).map(reEsc).join("|") + ")", "gi");
    return text.split(re).map((part, i) => (i % 2 ? `<mark>${esc(part)}</mark>` : esc(part))).join("");
  };
  const trim = (text, toks) => {
    if (text.length <= 190) return text;
    const low = text.toLowerCase();
    let at = -1;
    for (const t of toks) { const i = low.indexOf(t); if (i > -1 && (at < 0 || i < at)) at = i; }
    if (at < 0) return text.slice(0, 190).trimEnd() + "…";
    const s = Math.max(0, at - 70), e = Math.min(text.length, s + 190);
    return (s ? "…" : "") + text.slice(s, e).trim() + (e < text.length ? "…" : "");
  };

  function search(q) {
    const toks = tokens(q);
    const out = [];
    for (const d of docs) {
      const fields = [["Scripture", d.s], ["Quote", d.q], ["Point", d.p], ["Summary", [d.x]]];
      const title = d.t.toLowerCase();
      let score = 0, ok = true;
      for (const t of toks) {
        let hit = 0;
        if (title.includes(t)) hit += 10;
        for (const [k, arr] of fields) for (const s of arr) if (s.toLowerCase().includes(t)) { hit += k === "Scripture" ? 6 : k === "Summary" ? 4 : 3; break; }
        if (!hit) { ok = false; break; }
        score += hit;
      }
      if (!ok) continue;
      let best = null, bestN = 0;
      for (const [k, arr] of fields) for (const s of arr) {
        const low = s.toLowerCase();
        const n = toks.reduce((a, t) => a + (low.includes(t) ? 1 : 0), 0);
        if (n > bestN) { best = [k, s]; bestN = n; }
      }
      out.push({ d, score, snip: best });
    }
    return out.sort((a, b) => b.score - a.score).slice(0, 14);
  }

  const row = (d, snip, toks) => `<a class="cmd-item" role="option" href="${esc(d.u)}">
    <span class="cmd-t"><span>${hl(d.t, toks)}</span><span class="cmd-d">${esc(d.d)}</span></span>
    ${snip ? `<span class="cmd-s"><span class="cmd-k">${snip[0]}</span>${hl(trim(snip[1], toks), toks)}</span>` : ""}</a>`;

  function render() {
    const q = input.value.trim();
    if (!docs) { body.innerHTML = `<div class="cmd-empty">Loading the archive…</div>`; items = []; return; }
    const toks = tokens(q);
    if (!toks.length) {
      body.innerHTML = `<div class="cmd-group">Latest messages</div>` + docs.slice(0, 6).map((d) => row(d, ["Summary", d.x], [])).join("")
        + `<div class="cmd-empty" style="padding-top:22px">Search any word from a title, a notable point, a Scripture reference or a key quote.</div>`;
    } else {
      const res = search(q);
      body.innerHTML = res.length
        ? `<div class="cmd-group">${res.length} message${res.length === 1 ? "" : "s"}</div>` + res.map((r) => row(r.d, r.snip, toks)).join("")
        : `<div class="cmd-empty"><b>Nothing found for “${esc(q)}”</b>Try a shorter word, or check the spelling.</div>`;
    }
    items = [...body.querySelectorAll(".cmd-item")];
    setActive(0);
  }
  function setActive(i) {
    if (!items.length) return;
    active = (i + items.length) % items.length;
    items.forEach((el, k) => { el.classList.toggle("on", k === active); el.setAttribute("aria-selected", k === active); });
    items[active].scrollIntoView({ block: "nearest" });
  }
  function open(q = "") {
    lastFocus = document.activeElement;
    cmd.hidden = false;
    document.body.classList.add("cmd-open");
    input.value = q;
    render();
    load().then(render);
    requestAnimationFrame(() => { input.focus(); input.select(); });
  }
  function close() {
    if (cmd.hidden) return;
    cmd.hidden = true;
    document.body.classList.remove("cmd-open");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  input.addEventListener("input", render);
  body.addEventListener("pointermove", (e) => { const a = e.target.closest(".cmd-item"); if (a) { const i = items.indexOf(a); if (i > -1 && i !== active) setActive(i); } });
  cmd.addEventListener("click", (e) => { if (e.target.closest("[data-close]")) close(); });
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-open-search]");
    if (b) { e.preventDefault(); open(b.dataset.q || ""); }
  });
  addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); cmd.hidden ? open() : close(); return; }
    if (e.key === "/" && cmd.hidden && !isTyping(document.activeElement) && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); open(); return; }
    if (cmd.hidden) return;
    if (e.key === "Escape") { e.preventDefault(); close(); }
    else if (e.key === "ArrowDown") { e.preventDefault(); setActive(active + 1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); setActive(active - 1); }
    else if (e.key === "Enter" && items[active]) { e.preventDefault(); location.href = items[active].getAttribute("href"); }
    else if (e.key === "Tab") { e.preventDefault(); input.focus(); }
  });

  /* YouTube serves a grey placeholder image (120px wide) for missing
     thumbnail sizes; swap any such image for a real photo. */
  const fixThumb = (img) => {
    if (img.src.includes("i.ytimg.com") && img.naturalWidth > 0 && img.naturalWidth <= 120) {
      img.src = "/assets/apostle-borngreat.jpg";
    }
  };
  document.querySelectorAll('img[src*="i.ytimg.com"]').forEach((img) => {
    if (img.complete) fixThumb(img);
    else img.addEventListener("load", () => fixThumb(img), { once: true });
  });

  /* Mac shows the Command symbol instead of Ctrl */
  if (/Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent)) document.querySelectorAll("kbd").forEach((k) => { if (k.textContent === "Ctrl K") k.textContent = "⌘ K"; });
})();
