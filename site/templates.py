"""HTML templates for the Pneuma DomainTV Transcripts site.

Pure functions that return strings. build.py supplies the data; the look lives
in site/static/style.css, and behaviour in site/static/index.js + reader.js.
"""
import html

SITE_URL = "https://pneuma-domain-transcripts.pages.dev"
esc = html.escape

SPRITE = """
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
<defs>
<linearGradient id="flame-g" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E21D24"/><stop offset="1" stop-color="#ff8a8e"/></linearGradient>
<symbol id="i-flame" viewBox="0 0 24 24"><path d="M12.4 1.6c.7 3.4-1 5.3-2.7 7.2C8 10.7 6.3 12.6 6.3 15.5a5.9 5.9 0 0 0 11.8 0c0-2.4-1.1-4.2-2.4-5.6-.2 1.5-.9 2.5-2 3.1.6-3.9-.1-8-1.3-11.4Z" fill="url(#flame-g)" stroke="none"/><path d="M12.1 21.2a3 3 0 0 1-3-3c0-1.6 1-2.6 1.9-3.6.5-.6 1-1.2 1.2-2 1.6 1.6 2.9 3 2.9 5.1a3 3 0 0 1-3 3.5Z" fill="#fff" fill-opacity=".92" stroke="none"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></symbol>
<symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/></symbol>
<symbol id="i-arrow-right" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-arrow-left" viewBox="0 0 24 24"><path d="M19 12H5M11 6l-6 6 6 6"/></symbol>
<symbol id="i-external" viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></symbol>
<symbol id="i-chevron" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
<symbol id="i-video" viewBox="0 0 24 24"><rect x="3" y="6" width="14" height="12" rx="3"/><path d="m17 10 4-2.5v9L17 14"/></symbol>
<symbol id="i-list" viewBox="0 0 24 24"><path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 19.5V5a2 2 0 0 1 2-2h14v14H6a2 2 0 0 0-2 2.5ZM4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z" fill="currentColor" stroke="none"/></symbol>
</defs></svg>"""

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230B1E3A'/%3E"
           "%3Cpath d='M16.5 4c.9 4.6-1.4 7.2-3.6 9.8C10.600 16.300 8.500 18.700 8.500 22.500a7.500 7.500 0 0 0 15 0c0-3.100-1.400-5.500-3.200-7.400-.3 2-1.200 3.300-2.700 4 .8-5.200-.1-10.700-1.600-15.100Z' fill='%23E21D24'/%3E%3C/svg%3E")


BURGER_SCRIPT = """<script>
(function(){var b=document.querySelector(".burger"),m=document.getElementById("mnav");if(!b||!m)return;
b.addEventListener("click",function(){var open=m.hidden;m.hidden=!open;b.setAttribute("aria-expanded",String(open));b.classList.toggle("open",open);});
m.querySelectorAll("a").forEach(function(a){a.addEventListener("click",function(){m.hidden=true;b.setAttribute("aria-expanded","false");b.classList.remove("open");});});})();
</script>"""

def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def shell(title, body, *, assets_v, scripts="", description=None, current="", path="/", og_image=None):
    desc = description or ("Full transcriptions of Apostle Borngreat Clement's messages on Pneuma DomainTV. "
                           "The preaching, transcribed, with notable points.")
    full_title = "Pneuma DomainTV Transcripts" if not title else f"{title} · Pneuma DomainTV Transcripts"
    nav = lambda href, label, key: f'<a class="nv{" on" if current == key else ""}" href="{href}"{" aria-current=page" if current == key else ""}>{label}</a>'
    og = f'<meta property="og:image" content="{esc(og_image)}">' if og_image else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pneuma DomainTV Transcripts">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE_URL}{path}">
{og}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,500;0,700;0,900;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={assets_v}">
</head>
<body>
{SPRITE}
<header class="hd"><div class="wrap">
<a class="brand" href="/" aria-label="Pneuma DomainTV Transcripts, home"><img class="brand-logo" src="/assets/pdm-logo.png" alt="Pneuma Domain Ministry logo"><span class="word"><b>Pneuma Domain<i>TV</i></b><small>Transcripts</small></span></a>
<nav class="mainnav" aria-label="Main">{nav("/", "Messages", "home")}{nav("/series.html", "Series", "series")}{nav("/preacher.html", "The preacher", "preacher")}{nav("/about.html", "How it works", "about")}<a class="pill p-navy" href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">YouTube {ico("external")}</a></nav>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
</div></header>
<div class="mnav" id="mnav" hidden>
<a href="/">Messages</a><a href="/series.html">Teaching series</a><a href="/preacher.html">The preacher</a><a href="/about.html">How it works</a><a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Pneuma DomainTV on YouTube</a><a href="https://pneuma-domain-ministry.pages.dev/" target="_blank" rel="noopener noreferrer">Pneuma Domain Ministry</a>
</div>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="foot">
<div><a class="brand" href="/"><img class="brand-logo" src="/assets/pdm-logo.png" alt="Pneuma Domain Ministry logo"><span class="word"><b>Pneuma Domain<i>TV</i></b><small>Transcripts</small></span></a>
<p>The official home of the transcriptions of Apostle Borngreat Clement's messages on Pneuma DomainTV. The preaching, transcribed in full &mdash; newest first.</p></div>
<div><h5>Watch &amp; read</h5><ul><li><a href="/">All messages</a></li><li><a href="/series.html">Teaching series</a></li><li><a href="/preacher.html">The preacher</a></li><li><a href="/about.html">How it works</a></li></ul></div>
<div><h5>Ministry</h5><ul><li><a href="/preacher.html">About the preacher</a></li><li><a href="https://pneuma-domain-ministry.pages.dev/" target="_blank" rel="noopener noreferrer">Pneuma Domain Ministry</a></li><li><a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Pneuma DomainTV on YouTube</a></li></ul></div>
<div><h5>Connect</h5><ul><li><a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Watch on YouTube</a></li><li><a href="https://pneuma-domain-ministry.pages.dev/" target="_blank" rel="noopener noreferrer">Pneuma Domain Ministry</a></li><li><a href="/about.html">How it works</a></li></ul></div>
</div>
<div class="foot-bar"><span>Only transcribed messages are published here.</span><span>Pneuma DomainTV Transcripts</span></div>
</div></footer>
{scripts}
<script src="/assets/fx.js?v={assets_v}" defer></script>
{BURGER_SCRIPT}
</body>
</html>"""


RULES = [
    ("Oldest first.", "We start from the very first video on the channel and work forward in order."),
    ("Only videos over 1 hour.", "Any video of 1 hour or less is skipped, including 40 Days Gymtonguing prayer videos under 1 hour."),
    ("What is included.", "Healing &amp; Prophetic meetings, Higher Realm Apostolic Network (HIRAN), Sunday services, IGC / Gym-Tonguing Conference messages over 1 hour, Monday services, and any other teaching video over 1 hour."),
    ("Preaching only.", "Opening prayers, praises and worship are skipped. We go straight to where Apostle Borngreat starts preaching and stop when the teaching ends."),
    ("Full transcription, then notable points.", "Each message is transcribed in full, then the notable points are drawn out of the transcription."),
    ("On each message page.", "The embedded YouTube video first, then the Notable Points, then the Full Transcription."),
    ("Batches of 10.", "Ten in the morning, ten in the afternoon, ten in the evening."),
    ("Only transcribed messages are published.", "A message appears on this site only once its transcription is ready, never before."),
]

STEPS = [
    ("What is included?", "Healing & Prophetic meetings, Higher Realm Apostolic Network (HIRAN), Sunday services, IGC messages over one hour, Monday services, and any other teaching over one hour."),
    ("When does a message appear?", "Only once its transcription is ready, never before. The archive is transcribed oldest first, and shown newest first."),
    ("How are transcripts made?", "Transcribed from the preaching, then proofread and corrected sentence by sentence. Words that could not be recovered are marked [unclear]."),
    ("What is skipped?", "Opening prayers, praises and worship are skipped. The transcript starts where the teaching starts, and stops when the teaching ends."),
]

NOTE = ("Messages are transcribed from the video's auto-captions, then proofread and corrected sentence by sentence, "
        "because auto-captions often mis-hear the preacher. A few words may still be unclear; those are marked [unclear]. Nothing is invented.")


def rules_list():
    return '<ol class="rules">' + "".join(f"<li><strong>{t}</strong> {d}</li>" for t, d in RULES) + "</ol>"


def note_box(text=NOTE):
    return f'<div class="note">{ico("info")}<div><b>A note on accuracy.</b> {esc(text)}</div></div>'


def group_series(messages):
    import re as _re
    series = {}
    for m in messages:
        base = _re.sub(r"\s+(?:part|pt)\s*(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*$", "", m["display_title"], flags=_re.I).strip()
        series.setdefault(base, []).append(m)
    return series


def series_page(messages, data_json, assets_v=""):
    blocks = []
    for base, ms in group_series(messages).items():
        ds = [m["upload_date"] for m in ms]
        dr = f"{fmt_date_short(ds[0])}" + (f" – {fmt_date_short(ds[-1])}" if ds[0] != ds[-1] else "")
        links = "".join(
            f'<a class="srow" href="{"/" + m["_file"]}"><span class="srow-t">{html.escape(m["display_title"])}</span><span class="srow-d">{fmt_date_short(m["upload_date"])} · {fmt_dur_short(m["duration_sec"])}</span></a>'
            for m in ms
        )
        blocks.append(f'''<section class="series-panel reveal"><div class="series-head"><h2>{html.escape(base)}</h2><span class="count-pill">{len(ms)} message{"s" if len(ms) != 1 else ""} · {dr}</span></div>{links}</section>''')
    body = f'''<section class="wrap"><div class="pagehead"><p class="kicker">Teaching series</p><h1>Series</h1><p class="lead">Messages grouped by the teaching they belong to, in the order they were preached.</p></div>
<div class="series-list">{''.join(blocks)}</div></section>'''
    return shell("Teaching series — Pneuma DomainTV Transcripts", body, assets_v=assets_v, description="The preaching of Apostle Borngreat Clement, grouped by teaching series.", current="series", path="/series.html")


def preacher_page(messages, data_json, assets_v=""):
    mine = [m for m in reversed(messages) if m["speaker"] == "Apostle Borngreat Clement"]
    guest = [m for m in reversed(messages) if m["speaker"] != "Apostle Borngreat Clement"]
    rows = "".join(
        f'<a class="srow" href="{"/" + m["_file"]}"><span class="srow-t">{html.escape(m["display_title"])}</span><span class="srow-d">{fmt_date_short(m["upload_date"])} · {fmt_dur_short(m["duration_sec"])}</span></a>'
        for m in mine
    )
    guest_note = ""
    if guest:
        glinks = "".join(f'<a class="srow" href="{"/" + m["_file"]}"><span class="srow-t">{html.escape(m["display_title"])}</span><span class="srow-d">{html.escape(m["speaker"])} · {fmt_date_short(m["upload_date"])}</span></a>' for m in guest)
        guest_note = f'''<section class="series-panel reveal"><div class="series-head"><h2>Guest ministers</h2><span class="count-pill">{len(guest)} message{"s" if len(guest) != 1 else ""}</span></div>{glinks}</section>'''
    body = f'''<section class="wrap"><div class="pagehead"><p class="kicker">The preacher</p><h1>Apostle Borngreat Clement</h1></div>
<div class="preacher"><img class="preacher-photo" src="/assets/apostle-borngreat.jpg" alt="Apostle Borngreat Clement"><div><p class="lead">Host of Pneuma Domain Ministry, Nsukka — and the voice behind every message in this archive. His preaching is transcribed here in full, from the very first message on the channel, beginning with the preaching itself.</p>
<p class="lead">Watch the full channel on <a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Pneuma DomainTV</a>.</p></div></div>
<section class="series-panel reveal"><div class="series-head"><h2>His messages</h2><span class="count-pill">{len(mine)} transcribed</span></div>{rows}</section>
{guest_note}</section>'''
    return shell("Apostle Borngreat Clement — Pneuma DomainTV Transcripts", body, assets_v=assets_v, description="Apostle Borngreat Clement, host of Pneuma Domain Ministry, Nsukka — his messages, transcribed in full.", current="preacher", path="/preacher.html")


def index_page(messages, data_json, hero_quote, cats):
    n = len(messages)
    chips = '<button class="chip active" data-cat="" aria-pressed="true">All</button>' + "".join(
        f'<button class="chip" data-cat="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in cats)
    latest = messages[-1] if messages else None
    feat = ""
    if latest:
        ds = fmt_date_short(latest["upload_date"]).split()
        day, mon = ds[0], f"{ds[1]} {ds[2]}".upper()
        feat = f"""<div class="cd" aria-label="About this message"><span><b>{day}</b><i>{mon}</i></span><span><b>{fmt_dur_short(latest["duration_sec"])}</b><i>Duration</i></span><span><b>{latest["queue_no"]:03d}</b><i>Message</i></span><span><b>{n}</b><i>Transcribed</i></span></div>"""
    qa_cards = "".join(f'<div class="qa-card"><span class="n">{i + 1:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, (t, d) in enumerate(STEPS))
    ministry_html = f"""<section class="sec reveal"><div class="wrap">
<div class="rh"><div><span class="tag">Ministries</span><h2 class="h2">Pneuma Domain Ministry</h2></div></div>
<div class="series-grid">
<a class="series-card" href="https://pneuma-domain-ministry.pages.dev/" target="_blank" rel="noopener noreferrer"><span class="tag">The church</span><h3>Pneuma Domain Ministry</h3><span class="s">Host church in Nsukka &mdash; home of the Gym-Tonguing conferences and the messages in this archive.</span><span class="readmore">Visit the ministry {ico("arrow-right")}</span></a>
<a class="series-card" href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer"><span class="tag">The channel</span><h3>Pneuma DomainTV</h3><span class="s">Watch every message on YouTube &mdash; Sunday services, Healing &amp; Prophetic meetings, HIRAN and more.</span><span class="readmore">Open YouTube {ico("external")}</span></a>
<div class="series-card"><span class="tag">The conference</span><h3>Gym-Tonguing Conference 2026</h3><span class="s">7&ndash;10 December 2026, Salem City, Nsukka &mdash; the culmination of 40 days of Gym-Tonguing prayer.</span></div>
</div></div></section>"""
    quote = ""
    if hero_quote:
        q, m = hero_quote
        quote = f"""<section class="sec"><div class="wrap"><div class="panel quote-panel reveal">
<span class="tag">From the archive</span>
<blockquote>{esc(q)}</blockquote>
<div class="from"><span>{esc(m['display_title'])}</span><a href="/{m['_file']}">Read the message {ico("arrow-right")}</a></div>
</div></div></section>"""
    # ---- series cards: group messages by title without the "Part N" tail ----
    series = group_series(messages)
    series_cards = ""
    for base, ms in series.items():
        first, last = ms[0], ms[-1]
        dates = fmt_date_short(first['upload_date'])
        if last['upload_date'] != first['upload_date']:
            dates += f" &ndash; {fmt_date_short(last['upload_date'])}"
        series_cards += (f'<a class="series-card" href="/{first["_file"]}"><span class="tag">Series</span>'
                         f"<h3>{esc(base)}</h3><span class=\"s\">{len(ms)} message{'s' if len(ms) != 1 else ''} &middot; {dates}</span>"
                         f"<span class=\"readmore\">Start reading {ico('arrow-right')}</span></a>")
    series_html = f"""<section class="sec reveal"><div class="wrap">
<div class="rh"><div><span class="tag">Browse by series</span><h2 class="h2">Teaching series</h2></div></div>
<div class="series-grid">{series_cards}</div>
</div></section>""" if series_cards else ""
    preacher_html = """<section class="sec reveal"><div class="wrap"><div class="split2">
<div class="preacher-photo"><img src="/assets/apostle-borngreat.jpg" alt="Apostle Borngreat Clement preaching" loading="lazy"></div>
<div class="txt"><span class="tag">The preacher</span><h2 class="h2">Apostle Borngreat Clement</h2>
<p>Apostle Borngreat Clement is the host of Pneuma Domain Ministry in Nsukka. His messages on Pneuma DomainTV &mdash; Sunday services, Healing &amp; Prophetic meetings, the Higher Realm Apostolic Network and the Gym-Tonguing conferences &mdash; are being transcribed here, newest first, preaching only.</p>
<a class="pill big p-navy" href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Watch on YouTube """ + ico("external") + """</a></div>
</div></div></section>"""
    return f"""
<section class="hero" style="--hero-img:url('{esc(latest["thumbnail"]) if latest else ""}')"><svg class="rings" viewBox="0 0 820 820" aria-hidden="true"><g><circle cx="410" cy="410" r="130"/><circle cx="410" cy="410" r="220"/><circle cx="410" cy="410" r="310"/><circle cx="410" cy="410" r="400"/></g></svg>
<div class="wrap"><div class="copy">
<div class="chips"><span class="pill p-red chip-sm"><span class="dot"></span>Latest transcribed</span></div>
<h1 class="h1">{esc(latest["display_title"]) if latest else "Messages of Apostle Borngreat Clement"}</h1>
<p class="lead">{esc(latest["excerpt"]) if latest else "The preaching, transcribed in full, beginning with the very first message on the channel. Read it, search it, and keep the Word with you."}</p>
{feat}
<div class="btns"><a class="pill big p-navy" href="/{latest["_file"]}" >Read the message {ico("arrow-right")}</a><a class="pill big p-line" href="{esc(latest["youtube_url"]) if latest else "https://www.youtube.com/@pneumadomaintv"}" target="_blank" rel="noopener noreferrer">Watch on YouTube {ico("external")}</a></div>
</div></div></section>

<section class="sec" id="messages"><div class="wrap">
<div class="rh"><div><span class="tag">The archive</span><h2 class="h2">Latest messages</h2><p class="sec-lead">The preaching, transcribed in full &mdash; newest first. Search it, read it, and keep the Word with you.</p></div><span id="count" class="tnum" aria-live="polite"></span></div>
<div class="toolbar" role="search">
<div class="search">{ico("search")}<label class="sr-only" for="q">Search messages</label><input type="search" id="q" placeholder="Search messages by title, topic or category" autocomplete="off"></div>
<div class="tool-row">
<div class="chips" id="cats" role="group" aria-label="Filter by category">{chips}</div>
<div class="sortbox"><label for="sort">Sort</label><select id="sort"><option value="newest">Newest first</option><option value="oldest">Oldest first</option><option value="longest">Longest first</option></select></div>
</div></div>
<div class="bloglist" id="list"></div>
<div class="empty" id="empty" hidden><h3>No messages match that search</h3><p>Try a different word, or choose another category.</p></div>
<nav class="pager" id="pager" aria-label="Pagination"></nav>
</div></section>

<section class="sec reveal"><div class="wrap">
<div class="rh"><div><span class="tag">Questions, answered</span><h2 class="h2">How it works</h2></div><a class="pill p-line" href="/about.html">Full rules {ico("arrow-right")}</a></div>
<div class="qa-grid">{qa_cards}</div>
</div></section>
{quote}
{series_html}
{preacher_html}
{ministry_html}
<section class="sec"><div class="wrap"><div class="cta reveal">
<div><span class="tag" style="color:#a9cbec">Pneuma DomainTV</span><h2 class="h2">Watch every message on YouTube</h2><p>Each transcript sits beside its video. The full channel is always there when you want to watch.</p></div>
<a class="pill big p-white" href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener noreferrer">Open the channel {ico("external")}</a>
</div></div></section>
<script id="messages-data" type="application/json">{data_json}</script>"""


def fmt_dur_short(sec):
    h, rest = divmod(sec, 3600)
    mm = rest // 60
    return f"{h}h {mm:02d}m" if h else f"{mm} min"


def fmt_date_short(iso):
    from datetime import date
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%d %B %Y").lstrip("0")


def about_page(n):
    return f"""
<section class="phero"><div class="wrap"><div class="copy">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Messages</a>{ico("chevron")}<span>How it works</span></nav>
<h1 class="h1">How this archive <em>works</em></h1>
<p class="lead">{n} message{'s' if n != 1 else ''} transcribed so far, each one faithful to the preaching.</p>
</div></div></section>
<section class="sec"><div class="wrap">
<div class="panel">{rules_list()}</div>
<div style="max-width:860px;margin-top:18px">{note_box()}</div>
<a class="back" href="/">{ico("arrow-left")} Back to all messages</a>
</div></section>"""


def not_found_page():
    return f"""
<section class="phero"><div class="wrap"><div class="copy"><span class="tag">404</span><h1 class="h1">That page could not be <em>found</em></h1><p class="lead">The message you are looking for may have moved, or has not been published yet.</p>
<div class="btns"><a class="pill big p-navy" href="/">Back to all messages {ico("arrow-right")}</a></div></div></div></section>"""


def split_lead(point):
    """'**Title.** body' -> (title, body)."""
    import re
    m = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", point, re.S)
    return (m.group(1).strip(), m.group(2).strip()) if m else ("", point.replace("**", "").strip())


def detail_page(e, prev_e, next_e, fmt_date, fmt_dur, fmt_dur_short):
    pts = ""
    for p in e["_points"]:
        lead, body = split_lead(p)
        pts += f"<li><div>{'<strong>' + esc(lead) + '</strong>' if lead else ''}{esc(body)}</div></li>"
    refs = ""
    if e["_scripture"]:
        refs = ('<h3 class="sub-h">Scripture referenced</h3><ul class="refs">'
                + "".join(f'<li>{ico("book")}{esc(s)}</li>' for s in e["_scripture"]) + "</ul>")
    quotes = ""
    if e["_quotes"]:
        quotes = ('<h3 class="sub-h">Key quotes</h3>'
                  + "".join(f'<blockquote class="pull">&ldquo;{esc(q)}&rdquo;</blockquote>' for q in e["_quotes"]))
    paras = "".join(f"<p>{esc(p)}</p>" for p in e["_paras"])
    prev_l = (f'<a href="/{prev_e["_file"]}"><small>{ico("arrow-left")}Previous message</small><b>{esc(prev_e["display_title"])}</b></a>' if prev_e else "")
    next_l = (f'<a class="next" href="/{next_e["_file"]}"><small>Next message{ico("arrow-right")}</small><b>{esc(next_e["display_title"])}</b></a>' if next_e else "")
    pn = f'<div class="pn">{prev_l}{next_l}</div>' if (prev_l or next_l) else ""
    yt = e["youtube_url"]
    toc = (f'<li><a href="#video" data-toc="video">{ico("video")}Watch</a></li>'
           f'<li><a href="#points" data-toc="points">{ico("list")}Notable Points</a></li>'
           f'<li><a href="#transcript-block" data-toc="transcript-block">{ico("book")}Full Transcription</a></li>')
    return f"""
<div class="progress" id="progress" aria-hidden="true"></div>
<section class="dh"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Messages</a>{ico("chevron")}<span>{esc(e['display_title'])}</span></nav>
<div class="copy">
<div class="tags"><span class="badge">{esc(e['category'])}</span><span class="badge red tnum">Message {e['queue_no']:03d}</span></div>
<h1 class="h1">{esc(e['display_title'])}</h1>
<div class="date">{ico("calendar")}{fmt_date(e['upload_date'])}</div>
<div class="meta"><span>{ico("user")}{esc(e['speaker'])}</span><span class="tnum">{ico("clock")}{fmt_dur(e['duration_sec'])}</span><span class="tnum">{ico("book")}Preaching {e['preaching_start']} &ndash; {e['preaching_end']}</span></div>
</div></div></section>

<div class="wrap"><div class="d-layout">
<article class="d-main">
<div class="player" id="video"><iframe src="https://www.youtube.com/embed/{e['video_id']}" title="{esc(e['display_title'])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<div class="mobile-tools"><a href="{yt}" target="_blank" rel="noopener noreferrer">{ico("external")}Watch on YouTube</a><button type="button" data-size="down" aria-label="Smaller text">A&minus;</button><button type="button" data-size="up" aria-label="Larger text">A+</button></div>

<section class="block reveal" id="points"><div class="block-head"><div><span class="tag">Section 01</span><h2>Notable Points</h2></div></div>
<ol class="points">{pts}</ol>{refs}{quotes}</section>

<section class="block reveal" id="transcript-block"><div class="block-head"><div><span class="tag">Section 02</span><h2>Full Transcription</h2></div></div>
<div class="reader"><div class="transcript" id="transcript">{paras}</div>
<div class="reader-end">{ico("info")}<span>Transcribed from the video's auto-captions, then proofread and corrected sentence by sentence. Preaching only: opening prayers, praises and worship were skipped. Words that could not be recovered are marked [unclear].</span></div></div></section>
{pn}
<a class="back" href="/">{ico("arrow-left")} Back to all messages</a>
</article>
<aside class="d-aside" aria-label="Message tools"><div class="aside-in">
<div class="panel side"><h4>On this page</h4><ul class="toc">{toc}</ul></div>
<div class="panel side"><h4>Details</h4><dl class="kv"><div><dt>Preacher</dt><dd>{esc(e['speaker'])}</dd></div><div><dt>Length</dt><dd class="tnum">{fmt_dur_short(e['duration_sec'])}</dd></div><div><dt>Preaching</dt><dd class="tnum">{e['preaching_start']} &ndash; {e['preaching_end']}</dd></div></dl></div>
<div class="panel side"><h4>Reading size</h4><div class="size"><button class="sm" type="button" data-size="down" aria-label="Smaller text">A</button><button type="button" data-size="reset" aria-label="Reset text size">A</button><button class="lg" type="button" data-size="up" aria-label="Larger text">A</button></div></div>
<a class="pill big p-blue" style="width:100%" href="{yt}" target="_blank" rel="noopener noreferrer">{ico("video")}Watch on YouTube</a>
</div></aside>
</div></div>"""
