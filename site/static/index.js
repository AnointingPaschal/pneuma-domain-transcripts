/* Message list: search, category filter, sort, windowed pagination. */
(() => {
  const PER = 10;
  const DATA = JSON.parse(document.getElementById("messages-data").textContent).messages;
  const $ = (id) => document.getElementById(id);
  const list = $("list"), pager = $("pager"), countEl = $("count"), empty = $("empty");
  const params = new URLSearchParams(location.search);
  const state = {
    q: params.get("q") || "",
    cat: params.get("cat") || "",
    sort: params.get("sort") || "newest",
    page: Math.max(1, parseInt(params.get("page") || "1", 10) || 1),
  };

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const ico = (n) => `<svg class="icon" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const dur = (s) => { const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60); return h ? `${h}h ${String(m).padStart(2, "0")}m` : `${m} min`; };

  function filtered() {
    const q = state.q.trim().toLowerCase();
    let rows = DATA.filter((m) =>
      (!state.cat || m.category === state.cat) &&
      (!q || [m.title, m.excerpt, m.speaker, m.category].some((v) => v.toLowerCase().includes(q))));
    if (state.sort === "newest") rows = [...rows].reverse();
    if (state.sort === "longest") rows = [...rows].sort((a, b) => b.duration_sec - a.duration_sec);
    return rows;
  }

  function card(m, i) {
    return `<article class="post" style="animation-delay:${i * 55}ms">
      <a class="thumb" href="${esc(m.detail_page)}" tabindex="-1" aria-hidden="true">
        <img src="${esc(m.thumbnail)}" alt="" loading="lazy" decoding="async">
        <span class="dur tnum">${dur(m.duration_sec)}</span>
        <span class="play"><svg viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z"/></svg></span>
      </a>
      <div class="body">
        <div class="tags"><span class="badge">${esc(m.category)}</span><span class="badge red tnum">Message ${String(m.queue_no).padStart(3, "0")}</span></div>
        <h3><a href="${esc(m.detail_page)}">${esc(m.title)}</a></h3>
        <div class="date">${ico("calendar")}${esc(m.date_display)}</div>
        <div class="meta"><span>${ico("user")}${esc(m.speaker)}</span><span class="tnum">${ico("clock")}${dur(m.duration_sec)}</span></div>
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
    if (state.cat) p.set("cat", state.cat);
    if (state.sort !== "newest") p.set("sort", state.sort);
    if (state.page > 1) p.set("page", state.page);
    const qs = p.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : ""));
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
    list.innerHTML = slice.map(card).join("");

    if (pages === 1) { pager.innerHTML = ""; syncUrl(); return; }
    const nums = pageWindow(state.page, pages).map((n) =>
      n === "…" ? `<span class="gap" aria-hidden="true">…</span>`
        : `<button data-p="${n}" class="tnum${n === state.page ? " active" : ""}" ${n === state.page ? 'aria-current="page"' : ""} aria-label="Page ${n}">${n}</button>`).join("");
    pager.innerHTML = `<button data-p="prev" ${state.page === 1 ? "disabled" : ""}>${ico("arrow-left")}Prev</button>${nums}<button data-p="next" ${state.page === pages ? "disabled" : ""}>Next${ico("arrow-right")}</button><div class="showing tnum">Page ${state.page} of ${pages}</div>`;
    syncUrl();
  }

  pager.addEventListener("click", (e) => {
    const b = e.target.closest("button[data-p]");
    if (!b || b.disabled) return;
    const v = b.dataset.p;
    state.page = v === "prev" ? state.page - 1 : v === "next" ? state.page + 1 : parseInt(v, 10);
    render();
    $("messages").scrollIntoView({ behavior: "smooth", block: "start" });
  });

  const q = $("q"), sort = $("sort"), cats = $("cats");
  q.value = state.q; sort.value = state.sort;
  const setActive = () => cats.querySelectorAll(".chip").forEach((c) => {
    const on = c.dataset.cat === state.cat;
    c.classList.toggle("active", on); c.setAttribute("aria-pressed", on);
  });
  q.addEventListener("input", () => { state.q = q.value; state.page = 1; render(); });
  sort.addEventListener("change", () => { state.sort = sort.value; state.page = 1; render(); });
  cats.addEventListener("click", (e) => {
    const c = e.target.closest(".chip"); if (!c) return;
    state.cat = c.dataset.cat; state.page = 1; setActive(); render();
  });
  setActive();
  render();

  /* Reveal-on-scroll for sections below the fold. */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => { entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }); }, { threshold: .1 });
    document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
  } else { document.querySelectorAll(".reveal").forEach((el) => el.classList.add("in")); }
})();
