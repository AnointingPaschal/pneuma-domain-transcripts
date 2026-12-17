/* Home page: archive list (filter, sort, layout, windowed pagination),
   latest rail and the hero poster-stack parallax. */
(() => {
  const PER = 10;
  let DATA = [];
  let dataPromise = null;
  function loadData() {
    if (!dataPromise) dataPromise = fetch("/messages.json").then((r) => r.json()).then((d) => { DATA = d.messages || []; render(); buildIndex(); }).catch(() => { countEl.textContent = "Messages could not load — check your connection and refresh."; });
    return dataPromise;
  }
  function buildIndex() {
    const nav = $("tindex"); if (!nav || nav.dataset.done) return; nav.dataset.done = "1";
    const fmt = (iso) => { const d = new Date(iso + "T00:00:00"); return d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }); };
    nav.innerHTML = [...DATA].reverse().map((m) => `<a class="trow" href="${esc(m.detail_page)}"><span class="tno tnum">${String(m.display_no ?? m.queue_no).padStart(3, "0")}</span><span class="ttitle">${esc(m.title)}</span><span class="tdate">${fmt(m.date)}</span></a>`).join("");
  }
  const $ = (id) => document.getElementById(id);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const list = $("list"), pager = $("pager"), countEl = $("count"), empty = $("empty");
  const params = new URLSearchParams(location.search);
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };
  const state = {
    q: params.get("q") || "",
    f: params.get("f") || (params.get("cat") ? "c:" + params.get("cat") : ""),
    sort: params.get("sort") || "newest",
    page: Math.max(1, parseInt(params.get("page") || "1", 10) || 1),
    view: store.get("pneuma-view") === "grid" ? "grid" : "list",
  };

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const ico = (n) => `<svg class="icon" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const dur = (s) => { const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60); return h ? `${h}h ${String(m).padStart(2, "0")}m` : `${m} min`; };

  function filtered() {
    const q = state.q.trim().toLowerCase();
    let rows = DATA.filter((m) => {
      if (state.f.startsWith("y:") && !m.date.startsWith(state.f.slice(2))) return false;
      if (state.f.startsWith("c:") && m.category !== state.f.slice(2)) return false;
      return !q || [m.title, m.excerpt, m.speaker, m.category, m.date_display].some((v) => v.toLowerCase().includes(q));
    });
    if (state.sort === "newest") rows = [...rows].reverse();
    if (state.sort === "longest") rows = [...rows].sort((a, b) => b.duration_sec - a.duration_sec);
    return rows;
  }

  function card(m, i) {
    return `<article class="post" style="animation-delay:${Math.min(i, 9) * 50}ms">
      <a class="thumb" href="${esc(m.detail_page)}" tabindex="-1" aria-hidden="true">
        <img src="${esc(m.thumbnail)}" alt="" loading="lazy" decoding="async">
        <span class="dur tnum">${dur(m.duration_sec)}</span>
        <span class="play"><svg viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z"/></svg></span>
      </a>
      <div class="body">
        <div class="tags"><span class="badge">${esc(m.category)}</span><span class="badge red tnum">Message ${String(m.display_no ?? m.queue_no).padStart(3, "0")}</span></div>
        <h3><a href="${esc(m.detail_page)}">${esc(m.title)}</a></h3>
        <div class="date">${ico("calendar")}${esc(m.date_display)}</div>
        <div class="meta"><span>${ico("user")}${esc(m.speaker)}</span><span class="tnum">${ico("clock")}${dur(m.duration_sec)}</span><span>${ico("flame")}${esc(m.category)}</span><span class="tnum">${ico("book")}${m.read_min} min read</span></div>
        <p class="excerpt">${esc(m.excerpt)}</p>
        <span class="readmore">Read the message ${ico("arrow-right")}</span>
      </div>
    </article>`;
  }

  function pageWindow(page, pages) {
    if (pages <= 7) return Array.from({ length: pages }, (_, i) => i + 1);
    const set = new Set([1, pages, page - 1, page, page + 1]);
    if (page <= 3) [2, 3, 4].forEach((n) => set.add(n));
    if (page >= pages - 2) [pages - 1, pages - 2, pages - 3].forEach((n) => set.add(n));
    const nums = [...set].filter((n) => n >= 1 && n <= pages).sort((a, b) => a - b);
    const out = [];
    nums.forEach((n, i) => { if (i && n - nums[i - 1] > 1) out.push("…"); out.push(n); });
    return out;
  }

  function syncUrl() {
    const p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    if (state.f) p.set("f", state.f);
    if (state.sort !== "newest") p.set("sort", state.sort);
    if (state.page > 1) p.set("page", state.page);
    const qs = p.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + location.hash);
  }

  function render() {
    const rows = filtered();
    const pages = Math.max(1, Math.ceil(rows.length / PER));
    state.page = Math.min(state.page, pages);
    const start = (state.page - 1) * PER;
    const slice = rows.slice(start, start + PER);

    countEl.textContent = rows.length
      ? `Showing ${start + 1}–${Math.min(start + PER, rows.length)} of ${rows.length} message${rows.length === 1 ? "" : "s"}`
      : "No messages";
    empty.hidden = rows.length > 0;
    list.classList.toggle("is-grid", state.view === "grid");
    list.innerHTML = slice.map(card).join("");

    if (pages === 1) { pager.innerHTML = ""; syncUrl(); return; }
    const nums = pageWindow(state.page, pages).map((n) =>
      n === "…" ? `<span class="gap" aria-hidden="true">…</span>`
        : `<button data-p="${n}" class="tnum${n === state.page ? " active" : ""}" ${n === state.page ? 'aria-current="page"' : ""} aria-label="Page ${n}">${n}</button>`).join("");
    pager.innerHTML = `<button data-p="prev" ${state.page === 1 ? "disabled" : ""}>${ico("arrow-left")}Prev</button>${nums}<button data-p="next" ${state.page === pages ? "disabled" : ""}>Next${ico("arrow-right")}</button><div class="showing tnum">Showing ${start + 1}–${Math.min(start + PER, rows.length)} of ${rows.length} messages · Page ${state.page} of ${pages}</div>`;
    syncUrl();
  }

  pager.addEventListener("click", (e) => {
    const b = e.target.closest("button[data-p]");
    if (!b || b.disabled) return;
    const v = b.dataset.p;
    state.page = v === "prev" ? state.page - 1 : v === "next" ? state.page + 1 : parseInt(v, 10);
    render();
    $("messages").scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" });
  });

  const q = $("q"), sort = $("sort"), cats = $("cats"), views = document.querySelectorAll("[data-view]");
  q.value = state.q; sort.value = state.sort;
  const setActive = () => cats.querySelectorAll(".chip").forEach((c) => {
    const on = c.dataset.f === state.f;
    c.classList.toggle("active", on); c.setAttribute("aria-pressed", on);
  });
  const setView = () => views.forEach((b) => b.setAttribute("aria-pressed", b.dataset.view === state.view));
  q.addEventListener("input", () => { loadData(); state.q = q.value; state.page = 1; render(); });
  sort.addEventListener("change", () => { state.sort = sort.value; state.page = 1; render(); });
  cats.addEventListener("click", (e) => {
    const c = e.target.closest(".chip"); if (!c) return;
    state.f = c.dataset.f; state.page = 1; setActive(); render();
  });
  views.forEach((b) => b.addEventListener("click", () => { state.view = b.dataset.view; store.set("pneuma-view", state.view); setView(); render(); }));
  setActive(); setView();
  countEl.textContent = "Loading messages…";
  const lazy = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { loadData(); lazy.disconnect(); } }, { rootMargin: "800px" });
  [$("messages"), $("index")].forEach((el) => el && lazy.observe(el));
  const tbtn = $("tindex-load"); if (tbtn) tbtn.addEventListener("click", loadData);
  q.addEventListener("focus", loadData, { once: true });

  /* ---------- latest rail: arrows, edge state, mouse-drag ---------- */
  const rail = $("rail");
  if (rail) {
    const btns = [...document.querySelectorAll("[data-rail]")];
    const step = () => ((rail.querySelector(".rcard") || { getBoundingClientRect: () => ({ width: 380 }) }).getBoundingClientRect().width + 22);
    btns.forEach((b) => b.addEventListener("click", () => rail.scrollBy({ left: +b.dataset.rail * step(), behavior: reduced ? "auto" : "smooth" })));
    const upd = () => {
      if (btns[0]) btns[0].disabled = rail.scrollLeft < 4;
      if (btns[1]) btns[1].disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 4;
    };
    rail.addEventListener("scroll", upd, { passive: true });
    addEventListener("resize", upd);
    upd();
    rail.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); rail.scrollBy({ left: step(), behavior: "smooth" }); }
      if (e.key === "ArrowLeft") { e.preventDefault(); rail.scrollBy({ left: -step(), behavior: "smooth" }); }
    });
    let down = false, sx = 0, sl = 0, moved = false;
    rail.addEventListener("pointerdown", (e) => {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      down = true; moved = false; sx = e.clientX; sl = rail.scrollLeft;
    });
    addEventListener("pointermove", (e) => {
      if (!down) return;
      const dx = e.clientX - sx;
      if (Math.abs(dx) > 5) { moved = true; rail.style.scrollSnapType = "none"; rail.style.cursor = "grabbing"; }
      if (moved) rail.scrollLeft = sl - dx;
    });
    addEventListener("pointerup", () => {
      if (!down) return;
      down = false; rail.style.scrollSnapType = ""; rail.style.cursor = "";
    });
    rail.addEventListener("click", (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    rail.addEventListener("dragstart", (e) => e.preventDefault());
  }

  /* ---------- hero poster stack: pointer parallax ---------- */
  const stack = document.querySelector("[data-stack]");
  if (stack && !reduced && matchMedia("(hover:hover)").matches) {
    const hero = stack.closest(".hero");
    let raf = 0;
    hero.addEventListener("pointermove", (e) => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const r = hero.getBoundingClientRect();
        stack.style.setProperty("--px", ((e.clientX - r.left) / r.width - 0.5) * 2);
        stack.style.setProperty("--py", ((e.clientY - r.top) / r.height - 0.5) * 2);
      });
    });
    hero.addEventListener("pointerleave", () => { stack.style.setProperty("--px", 0); stack.style.setProperty("--py", 0); });
  }

  /* ---------- hero poster stack: reshuffle rotation ---------- */
  const stackDataEl = document.getElementById("stack-data");
  if (stack && stackDataEl && !reduced) {
    let items = [];
    try { items = JSON.parse(stackDataEl.textContent); } catch {}
    const cards = [...stack.querySelectorAll(".sk")];
    if (items.length > 3 && cards.length === 3) {
      let next = 3, busy = false, paused = false;
      const setCard = (card, item) => {
        card.href = item.href;
        card.setAttribute("aria-label", item.title);
        const img = card.querySelector("img"); if (img) img.src = item.img;
        const t = card.querySelector(".ovtitle"); if (t) t.textContent = item.title;
        const meta = card.querySelector(".ovmeta"); if (meta) meta.textContent = item.meta;
        const ovt = card.querySelector(".ovt");
        let badge = card.querySelector(".badge.on-dark");
        if (item.badge && !badge && ovt) {
          badge = document.createElement("span");
          badge.className = "badge on-dark";
          badge.innerHTML = '<span class="dot"></span>Latest message';
          ovt.prepend(badge);
        } else if (!item.badge && badge) badge.remove();
      };
      const syncA11y = () => cards.forEach((c) => {
        const front = c.classList.contains("sk-1") && !c.classList.contains("leaving");
        c.tabIndex = front ? 0 : -1;
        if (front) c.removeAttribute("aria-hidden"); else c.setAttribute("aria-hidden", "true");
      });
      const rotate = () => {
        if (busy || paused || document.hidden) return;
        busy = true;
        const front = cards.find((c) => c.classList.contains("sk-1"));
        const mid = cards.find((c) => c.classList.contains("sk-2"));
        const back = cards.find((c) => c.classList.contains("sk-3"));
        if (!front || !mid || !back) { busy = false; return; }
        front.classList.add("leaving");
        mid.classList.replace("sk-2", "sk-1");
        back.classList.replace("sk-3", "sk-2");
        syncA11y();
        setTimeout(() => {
          setCard(front, items[next % items.length]); next++;
          front.classList.remove("leaving", "sk-1");
          front.classList.add("sk-3", "entering");
          setTimeout(() => { front.classList.remove("entering"); busy = false; }, 680);
        }, 660);
      };
      stack.addEventListener("pointerenter", () => { paused = true; });
      stack.addEventListener("pointerleave", () => { paused = false; });
      stack.addEventListener("focusin", () => { paused = true; });
      stack.addEventListener("focusout", () => { paused = false; });
      syncA11y();
      setInterval(rotate, 4500);
    }
  }
})();

/* hero photo slideshow */
(function(){var w=document.querySelector("[data-slides]");if(!w)return;var s=w.querySelectorAll(".hs");if(s.length<2)return;
if(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)return;var i=0;
setInterval(function(){s[i].classList.remove("on");i=(i+1)%s.length;s[i].classList.add("on")},6500)})();
