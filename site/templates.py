"""HTML templates for the Pneuma DomainTV Messages site.

Pure functions that return strings. build.py supplies the data; the look lives
in site/static/style.css, and behaviour in site/static/app.js + index.js + reader.js.

Rules this file must keep (see README "Site rules"):
- No stats boxes. The only count shown is the number of messages.
- Only finished messages appear. Nothing queued, nothing "coming soon".
- Blog layout: thumbnail beside the title, date directly below the title,
  then speaker, duration, category, excerpt.
- Detail page order: title, date, speaker/duration/category, video first,
  then the message: Prepared Transcript by default when a sermon exists,
  with Raw Transcript one tap away; otherwise Raw Transcript
  only. No points section on message pages (2026-12-17).
- Palette: navy #0B1E3A, Pneuma blue #2D72B7, flame red #E21D24, white / soft
  warm background. No gold.
"""
import html
import json
import re
from datetime import date

from bio import BIO_FACTS, BIO_INTRO, BIO_SECTIONS, BIO_TITLE

SITE_URL = "https://pneuma-domain-transcripts.pages.dev"
YT_CHANNEL = "https://www.youtube.com/@pneumadomaintv"
MINISTRY = "https://pneuma-domain-ministry.pages.dev/"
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
<symbol id="i-arrow-up-right" viewBox="0 0 24 24"><path d="M7 17 17 7M8 7h9v9"/></symbol>
<symbol id="i-external" viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></symbol>
<symbol id="i-chevron" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
<symbol id="i-video" viewBox="0 0 24 24"><rect x="3" y="6" width="14" height="12" rx="3"/><path d="m17 10 4-2.5v9L17 14"/></symbol>
<symbol id="i-list" viewBox="0 0 24 24"><path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 19.5V5a2 2 0 0 1 2-2h14v14H6a2 2 0 0 0-2 2.5ZM4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol>
<symbol id="i-sparkle" viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6.3 6.3l2.4 2.4M15.3 15.3l2.4 2.4M17.7 6.3l-2.4 2.4M8.7 15.3l-2.4 2.4"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="3"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></symbol>
<symbol id="i-link" viewBox="0 0 24 24"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></symbol>
<symbol id="i-share" viewBox="0 0 24 24"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"/></symbol>
<symbol id="i-grid" viewBox="0 0 24 24"><rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/></symbol>
<symbol id="i-rows" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="m6 15 6-6 6 6"/></symbol>
<symbol id="i-down" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z" fill="currentColor" stroke="none"/></symbol>
</defs></svg>"""

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230B1E3A'/%3E"
           "%3Cpath d='M16.5 4c.9 4.6-1.4 7.2-3.6 9.8C10.600 16.300 8.500 18.700 8.500 22.500a7.500 7.500 0 0 0 15 0c0-3.100-1.400-5.500-3.200-7.400-.3 2-1.200 3.300-2.700 4 .8-5.200-.1-10.700-1.600-15.100Z' fill='%23E21D24'/%3E%3C/svg%3E")


def _ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


ORG_LD = {"@type": "Organization", "name": "Pneuma Domain Ministry International",
          "url": MINISTRY, "logo": SITE_URL + "/assets/pdm-logo.png",
          "sameAs": [YT_CHANNEL, MINISTRY]}
PERSON_LD = {"@type": "Person", "name": "Apostle Borngreat Clement",
             "alternateName": "Apostle Borngreat Boniface Clement",
             "jobTitle": "Founder and President, Pneuma Domain Ministry International",
             "image": SITE_URL + "/assets/apostle-borngreat.jpg",
             "url": SITE_URL + "/preacher",
             "worksFor": {"@type": "Organization", "name": "Pneuma Domain Ministry International"},
             "sameAs": [YT_CHANNEL]}


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def slugify(text):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")) or "series"


def fmt_dur_short(sec):
    h, rest = divmod(sec, 3600)
    mm = rest // 60
    return f"{h}h {mm:02d}m" if h else f"{mm} min"


def fmt_date_short(iso):
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%d %B %Y").lstrip("0")


def yt_hires(video_id, fallback):
    """maxres thumbnail with a graceful fallback to the manifest thumbnail."""
    return (f'src="https://i.ytimg.com/vi/{esc(video_id)}/maxresdefault.jpg" '
            f'onerror="this.onerror=null;this.src=\'{esc(fallback)}\'"')


def shell(title, body, *, assets_v, scripts="", description=None, current="", path="/", og_image=None, json_ld=None, noindex=False):
    desc = description or ("The messages of Apostle Borngreat Clement on Pneuma DomainTV, in full. "
                           "Read, search and watch every message.")
    full_title = "Pneuma DomainTV Messages" if not title else f"{title} · Pneuma DomainTV"
    nav = lambda href, label, key: (f'<a class="nv{" on" if current == key else ""}" href="{href}"'
                                    f'{" aria-current=page" if current == key else ""}>{label}</a>')
    desc = desc.strip()
    if len(desc) > 160:
        desc = desc[:157].rsplit(" ", 1)[0] + "…"
    img = og_image or (SITE_URL + "/assets/apostle-borngreat.jpg")
    canonical = SITE_URL + path
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    ld = _ld(json_ld) if json_ld else ""
    return f"""<!DOCTYPE html>
<html lang="en-NG" data-v="{assets_v}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="author" content="Apostle Borngreat Clement">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#fbf9f5">
<meta name="color-scheme" content="light">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pneuma DomainTV Messages">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_NG">
<meta property="og:image" content="{esc(img)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(img)}">
{ld}
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://i.ytimg.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,300..900;1,300..900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={assets_v}">
<noscript><style>.reveal{{opacity:1!important;transform:none!important}}</style></noscript>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
<header class="hd" id="top"><div class="hd-bar">
<a class="brand" href="/" aria-label="Pneuma DomainTV Messages, home"><img class="brand-logo" src="/assets/pdm-logo.png" alt="" width="40" height="40"><span class="word"><b>Pneuma Domain<i>TV</i></b><small>Messages</small></span></a>
<nav class="mainnav" aria-label="Main">{nav("/", "Messages", "home")}{nav("/series", "Series", "series")}{nav("/scriptures", "Scriptures", "scriptures")}{nav("/preacher", "About Apostle Borngreat Clement", "preacher")}</nav>
<button class="srch-btn" type="button" data-open-search aria-label="Search all messages">{ico("search")}<span class="lbl">Search</span><kbd>Ctrl K</kbd></button>
<a class="pill p-ink hd-yt" href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">YouTube {ico("arrow-up-right")}</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
</div>
<div class="mnav" id="mnav" hidden>
<a href="/">Messages</a><a href="/series">Teaching series</a><a href="/scriptures">Scriptures used</a><a href="/preacher">About Apostle Borngreat Clement</a><a href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">Pneuma DomainTV on YouTube</a>
</div></header>

<main id="main">
{body}
</main>

<footer><div class="wrap">
<div class="foot">
<div class="foot-brand"><a class="brand" href="/"><img class="brand-logo" src="/assets/pdm-logo.png" alt="" width="40" height="40" loading="lazy"><span class="word"><b>Pneuma Domain<i>TV</i></b><small>Messages</small></span></a>
<p>The official home of the messages of Apostle Borngreat Clement on Pneuma DomainTV. Every message in full &mdash; newest first.</p></div>
<div><h5>Read</h5><ul><li><a href="/">All messages</a></li><li><a href="/series">Teaching series</a></li><li><a href="/scriptures">Scriptures used</a></li><li><a href="/preacher">About Apostle Borngreat Clement</a></li></ul></div>
<div><h5>Ministry</h5><ul><li><a href="/preacher">About Apostle Borngreat Clement</a></li></ul></div>
<div><h5>Watch</h5><ul><li><a href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">Pneuma DomainTV on YouTube</a></li></ul></div>
</div>
<div class="foot-mark" aria-hidden="true">Pneuma</div>
<div class="foot-bar"><span>Pneuma DomainTV Messages</span><span>Pneuma Domain Ministry International</span></div>
</div></footer>

<div class="cmd" id="cmd" hidden>
<div class="cmd-scrim" data-close></div>
<div class="cmd-panel" role="dialog" aria-modal="true" aria-label="Search messages">
<div class="cmd-input">{ico("search")}<input id="cmd-q" type="text" inputmode="search" enterkeyhint="search" placeholder="Search messages, scripture&hellip;" autocomplete="off" spellcheck="false" aria-label="Search"><button type="button" class="cmd-x" data-close aria-label="Close search">Esc</button></div>
<div class="cmd-body" id="cmd-body" aria-live="polite"></div>
<div class="cmd-foot"><span><kbd>&uarr;</kbd><kbd>&darr;</kbd> move</span><span><kbd>&crarr;</kbd> open</span><span><kbd>Esc</kbd> close</span></div>
</div></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
{scripts}
<script src="/assets/app.js?v={assets_v}" defer></script>
</body>
</html>"""


RULES = [
    ("Oldest first.", "We start from the very first video on the channel and work forward in order."),
    ("Only videos over 1 hour.", "Any video of 1 hour or less is skipped, including 40 Days Gymtonguing prayer videos under 1 hour."),
    ("What is included.", "Healing &amp; Prophetic meetings, Higher Realm Apostolic Network (HIRAN), Sunday services, IGC / Gym-Tonguing Conference messages over 1 hour, Monday services, and any other teaching video over 1 hour."),
    ("Preaching only.", "Opening prayers, praises and worship are skipped. We go straight to where Apostle Borngreat starts preaching and stop when the teaching ends."),
    ("Prepared Transcript.", "Each message is prepared for teaching as a complete sermon &mdash; its title, teacher and texts, the teaching set out in order with its scriptures, and a closing prayer."),
    ("On each message page.", "The embedded YouTube video first, then the Prepared Transcript, with the Raw Transcript &mdash; the complete text exactly as preached &mdash; one tap away."),
    ("Scriptures used.", "Every scripture the Apostle uses in his teaching is gathered on its own page, with the complete verse and what it is talking about from his own explanation."),
    ("Only finished messages are published.", "A message appears on this site only once it has been fully prepared and proofread, never before."),
]


NOTE = ("Every message is proofread and corrected sentence by sentence against the recording. "
        "A few words may still be unclear; those are marked [unclear]. Nothing is invented.")


def rules_list():
    return '<ol class="rules">' + "".join(f"<li><div><strong>{t}</strong> {d}</div></li>" for t, d in RULES) + "</ol>"


def note_box(text=NOTE):
    return f'<div class="note">{ico("info")}<div><b>A note on accuracy.</b> {esc(text)}</div></div>'


_NUM = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)"


_ALIASES = {"the creativity of faith": "Creativity in Faith"}


def _series_base(title):
    t = re.sub(r"\s*\(\s*(?:part|pt)\s*" + _NUM + r"\s*\)\s*$", "", title, flags=re.I)
    t = re.sub(r"\s+(?:part|pt)\s*" + _NUM + r"\s*$", "", t, flags=re.I)
    t = re.sub(r"\s+\d+\s*$", "", t)
    t = t.strip()
    return _ALIASES.get(t.lower(), t)


def group_series(messages):
    """Group by title family. Every message lands in some group; use
    real_series() for the groups that are genuinely series (2+ messages)."""
    bases = [(m, _series_base(m["display_title"])) for m in messages]
    # "Topic: subtitle" titles join the topic's series when others share the topic
    prefix_count = {}
    for _, b in bases:
        if ": " in b:
            k = _ALIASES.get(b.split(": ", 1)[0].strip().lower(), b.split(": ", 1)[0].strip())
            prefix_count[k] = prefix_count.get(k, 0) + 1
    series = {}
    for m, b in bases:
        if ": " in b:
            k = _ALIASES.get(b.split(": ", 1)[0].strip().lower(), b.split(": ", 1)[0].strip())
            if prefix_count.get(k, 0) >= 2:
                b = k
        series.setdefault(b, []).append(m)
    return series


def real_series(messages):
    return {b: ms for b, ms in group_series(messages).items() if len(ms) >= 2}


def srow(m, right=None):
    right = right if right is not None else f'{fmt_date_short(m["upload_date"])} · {fmt_dur_short(m["duration_sec"])}'
    return (f'<a class="srow" href="/{m["_url"]}"><span class="srow-t">{esc(m["display_title"])}</span>'
            f'<span class="srow-d">{esc(right)}</span>{ico("arrow-right")}</a>')


def pagehead(kicker, title, lead=""):
    return (f'<div class="pagehead"><span class="tag">{esc(kicker)}</span><h1 class="display sm">{title}</h1>'
            + (f'<p class="lead">{lead}</p>' if lead else "") + "</div>")


def series_page(messages, data_json, assets_v=""):
    blocks = []
    items = sorted(real_series(messages).items(), key=lambda kv: kv[1][-1]["upload_date"], reverse=True)
    for base, ms in items:
        ds = [m["upload_date"] for m in ms]
        dr = fmt_date_short(ds[0]) + (f" \u2013 {fmt_date_short(ds[-1])}" if ds[0] != ds[-1] else "")
        links = "".join(srow(m) for m in ms)
        thumb = f'<img src="{esc(ms[0]["thumbnail"])}" alt="" loading="lazy" decoding="async">'
        blocks.append(
            f'<details class="sacc" id="{slugify(base)}"><summary><span class="series-thumb">{thumb}</span>'
            f'<span class="sacc-t"><b>{esc(base)}</b><span class="count-pill">{len(ms)} messages \u00b7 {dr}</span></span>'
            f'<span class="sacc-chev">{ico("down")}</span></summary><div class="sacc-body">{links}</div></details>')
    body = (f'<section class="wrap">{pagehead("Teaching series", "Messages grouped by <em>series</em>", f"{len(items)} multi-part teachings, newest first. Open one to see its messages in order.")}'
            f'<div class="sgrid">{"".join(blocks)}</div></section>'
            '<script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var d=document.getElementById(h);'
            'if(d&&d.tagName==="DETAILS"){d.open=true;setTimeout(function(){d.scrollIntoView({block:"center"})},60)}}o();addEventListener("hashchange",o)})();</script>')
    return shell("Teaching series", body, assets_v=assets_v,
                 description="The preaching of Apostle Borngreat Clement on Pneuma DomainTV, grouped by teaching series — every multi-part teaching with its messages in order.",
                 current="series", path="/series",
                 json_ld={"@context": "https://schema.org", "@type": "CollectionPage",
                          "name": "Teaching series · Pneuma DomainTV",
                          "url": SITE_URL + "/series", "about": PERSON_LD})


NT_BOOKS = {"Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians",
            "Galatians", "Ephesians", "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians",
            "1 Timothy", "2 Timothy", "Titus", "Philemon", "Hebrews", "James", "1 Peter", "2 Peter",
            "1 John", "2 John", "3 John", "Jude", "Revelation"}


def scriptures_page(groups, assets_v=""):
    """Separate page: every scripture used by Apostle Borngreat Clement, by book
    in Bible order, with Old / New Testament tabs, a book picker and a filter.
    Each verse is a compact collapsible card (complete KJV verse, then every
    message it was used in with his explanation).
    groups: [(book, [{ref, verse, uses: [{title, file, date, note}]}])]"""
    def tst(book):
        return "nt" if book in NT_BOOKS else "ot" if book != "Other" else "x"
    total_refs = sum(len(refs) for _, refs in groups)
    n_ot = sum(len(r) for b, r in groups if tst(b) == "ot")
    n_nt = sum(len(r) for b, r in groups if tst(b) == "nt")
    chips = "".join(f'<button type="button" class="bk" data-book="{slugify(book)}" data-t="{tst(book)}" aria-pressed="false">'
                    f'{esc(book)}<i>{len(refs)}</i></button>' for book, refs in groups)
    sections = ""
    for book, refs in groups:
        cards = ""
        for r in refs:
            uses = ""
            for u in r["uses"]:
                note = f'<p class="scr-note">{esc(u["note"])}</p>' if u["note"] else ""
                uses += (f'<div class="scr-use"><a class="scr-use-t" href="/{esc(u["file"])}">'
                         f'{esc(u["title"])}</a><span class="scr-use-d">{esc(u["date"])}</span>{note}</div>')
            search = esc((r["ref"] + " " + r["verse"] + " "
                          + " ".join(u["title"] + " " + u["note"] for u in r["uses"])).lower())
            n = len(r["uses"])
            cards += (f'<details class="scr" data-search="{search}"><summary>'
                      f'<span class="scr-top"><b>{esc(r["ref"])}</b><span class="scr-n">{n} message{"s" if n != 1 else ""}</span>'
                      f'<span class="scr-chev">{ico("down")}</span></span>'
                      f'<span class="scr-v">{esc(r["verse"])}</span></summary>'
                      f'<div class="scr-body">{uses}</div></details>')
        sections += (f'<section class="scr-book" id="book-{slugify(book)}" data-t="{tst(book)}" data-book="{slugify(book)}">'
                     f'<h2 class="scr-book-h">{esc(book)}<span class="tnum">{len(refs)}</span></h2>'
                     f'<div class="scr-list">{cards}</div></section>')
    body = f"""
<section class="phero scr-hero"><div class="wrap"><div class="copy">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Messages</a>{ico("chevron")}<span>Scriptures used</span></nav>
<h1 class="display sm">Scriptures used by <em>Apostle Borngreat Clement</em></h1>
<p class="lead">Every scripture he uses in his teaching &mdash; the complete verse (King James Version) and what it is talking about, from his own explanation. {total_refs} scriptures so far, and the page grows as more messages are added.</p>
</div></div></section>
<div class="scr-bar"><div class="wrap">
<div class="scr-row">
<div class="scr-tabs" role="tablist" aria-label="Testament">
<button type="button" role="tab" data-tab="all" aria-selected="true">All<i>{total_refs}</i></button>
<button type="button" role="tab" data-tab="ot" aria-selected="false">Old Testament<i>{n_ot}</i></button>
<button type="button" role="tab" data-tab="nt" aria-selected="false">New Testament<i>{n_nt}</i></button></div>
<div class="scr-filter">{ico("search")}<input id="scr-q" type="search" placeholder="Filter by reference, verse or topic&hellip;" autocomplete="off" aria-label="Filter scriptures"></div>
</div>
<div class="scr-books" id="scr-books" role="group" aria-label="Books of the Bible">{chips}</div>
</div></div>
<section class="sec scr-main"><div class="wrap">
<div class="scr-meta"><span id="scr-count" class="tnum" aria-live="polite"></span><button type="button" id="scr-all" class="scr-link">Expand all</button></div>
{sections}
<p class="scr-none" id="scr-none" hidden>No scripture matches that filter.</p>
</div></section>
<script>(function(){{
var tab='all',book='',qs=document.getElementById('scr-q'),secs=[].slice.call(document.querySelectorAll('.scr-book')),
chips=[].slice.call(document.querySelectorAll('.bk')),tabs=[].slice.call(document.querySelectorAll('[data-tab]')),
cnt=document.getElementById('scr-count'),none=document.getElementById('scr-none'),tog=document.getElementById('scr-all'),expanded=false;
function apply(){{var t=qs.value.trim().toLowerCase(),shown=0;
chips.forEach(function(c){{var ok=tab==='all'||c.dataset.t===tab;c.hidden=!ok;c.setAttribute('aria-pressed',c.dataset.book===book?'true':'false');}});
secs.forEach(function(sec){{var ok=(tab==='all'||sec.dataset.t===tab)&&(!book||sec.dataset.book===book),vis=0;
sec.querySelectorAll('.scr').forEach(function(c){{var m=ok&&(!t||c.dataset.search.indexOf(t)>-1);c.hidden=!m;if(m){{vis++;if(t&&vis<=6)c.open=true;}}}});
sec.hidden=!vis;shown+=vis;}});
cnt.textContent=shown+' scripture'+(shown===1?'':'s');none.hidden=shown>0;}}
tabs.forEach(function(b){{b.addEventListener('click',function(){{tab=b.dataset.tab;book='';
tabs.forEach(function(x){{x.setAttribute('aria-selected',x===b?'true':'false')}});apply();}});}});
chips.forEach(function(c){{c.addEventListener('click',function(){{book=(book===c.dataset.book)?'':c.dataset.book;apply();
if(book){{var s=document.getElementById('book-'+book);if(s)window.scrollTo({{top:s.getBoundingClientRect().top+scrollY-150,behavior:'smooth'}});}}}});}});
qs.addEventListener('input',apply);
tog.addEventListener('click',function(){{expanded=!expanded;document.querySelectorAll('.scr:not([hidden])').forEach(function(c){{c.open=expanded}});tog.textContent=expanded?'Collapse all':'Expand all';}});
var h=location.hash.match(/^#book-(.+)$/);if(h){{var c=chips.filter(function(x){{return x.dataset.book===h[1]}})[0];if(c){{tab=c.dataset.t;book=h[1];tabs.forEach(function(x){{x.setAttribute('aria-selected',x.dataset.tab===tab?'true':'false')}});}}}}
apply();}})();</script>"""
    return shell("Scriptures used by Apostle Borngreat Clement", body, assets_v=assets_v,
                 json_ld={"@context": "https://schema.org", "@type": "CollectionPage",
                          "name": "Scriptures used by Apostle Borngreat Clement",
                          "url": SITE_URL + "/scriptures", "about": PERSON_LD},
                 description="Every scripture used by Apostle Borngreat Clement in his teaching, "
                             "with the complete verse and his own explanation of what it is talking about.",
                 current="scriptures", path="/scriptures")


def preacher_page(messages, data_json, assets_v=""):
    mine = [m for m in reversed(messages) if m["speaker"] == "Apostle Borngreat Clement"]
    guest = [m for m in reversed(messages) if m["speaker"] != "Apostle Borngreat Clement"]
    rows = "".join(srow(m) for m in mine)
    guest_note = ""
    if guest:
        glinks = "".join(srow(m, f'{m["speaker"]} · {fmt_date_short(m["upload_date"])}') for m in guest)
        guest_note = (f'<section class="series-panel reveal"><div class="series-head"><div><h2>Guest ministers</h2>'
                      f'<span class="count-pill">{len(guest)} message{"s" if len(guest) != 1 else ""}</span></div></div>{glinks}</section>')
    intro = "".join(f'<p class="lead">{esc(p)}</p>' for p in BIO_INTRO)
    facts = "".join(f'<div class="fact"><span>{esc(k)}</span><strong>{esc(v)}</strong></div>' for k, v in BIO_FACTS)
    bio_html = ""
    for i, (heading, blocks) in enumerate(BIO_SECTIONS, 1):
        inner = ""
        for kind, content in blocks:
            if kind == "p":
                inner += f"<p>{esc(content)}</p>"
            elif kind == "h3":
                inner += f"<h3>{esc(content)}</h3>"
            elif kind in ("ul", "ol"):
                inner += f"<{kind}>" + "".join(f"<li>{esc(x)}</li>" for x in content) + f"</{kind}>"
        bio_html += (f'<section class="bio-sec reveal"><h2><span class="bio-no tnum">{i:02d}</span>{esc(heading)}</h2>{inner}</section>')
    body = f'''<section class="wrap">{pagehead("About", "Apostle Borngreat <em>Clement</em>", esc(BIO_TITLE))}
<div class="preacher">
<div class="arch"><img src="/assets/apostle-borngreat.jpg" alt="Apostle Borngreat Clement" width="480" height="520"><span class="arch-chip">{ico("flame")}Apostle Borngreat Clement</span></div>
<div class="preacher-txt">{intro}
<div class="facts">{facts}</div>
<p class="lead">Watch the full channel on <a href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">Pneuma DomainTV</a>.</p></div></div>
<div class="bio">{bio_html}</div>
</section>'''
    return shell("About Apostle Borngreat Clement", body, assets_v=assets_v,
                 description="Apostle Borngreat Boniface Clement, Founder and President of Pneuma Domain Ministry International — biography and ministerial profile.",
                 current="preacher", path="/preacher",
                 json_ld={"@context": "https://schema.org", "@type": "ProfilePage",
                          "url": SITE_URL + "/preacher", "mainEntity": PERSON_LD})


def index_page(messages, data_json, cats):
    n = len(messages)
    latest = messages[-1] if messages else None
    newest = list(reversed(messages))
    series = real_series(messages)

    # ---- filter chips: years (and categories when there is more than one) ----
    years = sorted({m["upload_date"][:4] for m in messages}, reverse=True)
    chips = '<button class="chip active" data-f="" aria-pressed="true">All</button>'
    chips += "".join(f'<button class="chip" data-f="y:{y}" aria-pressed="false">{y}</button>' for y in years)
    if len(cats) > 1:
        chips += "".join(f'<button class="chip" data-f="c:{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in cats)

    # ---- hero ----
    stack = ""
    if latest:
        # Reshuffling poster stack: 3 visible cards cycling through the 6 newest
        # messages (index.js rotates them). Images are build-verified (_hires).
        import json as _json
        stack_msgs = newest[:6]
        cards = []
        for i, m in enumerate(stack_msgs[:3]):
            badge = '<span class="badge on-dark"><span class="dot"></span>Latest message</span>' if i == 0 else ""
            overlay = (f'<span class="shade"></span><span class="ovt">{badge}'
                       f'<span class="ovtitle">{esc(m["display_title"])}</span>'
                       f'<span class="ovmeta">{fmt_date_short(m["upload_date"])} &middot; {fmt_dur_short(m["duration_sec"])}</span></span>'
                       f'<span class="play"><svg viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z"/></svg></span>')
            cards.append(f'<a class="sk sk-{i + 1}" href="/{m["_url"]}" tabindex="{0 if i == 0 else -1}" aria-label="{esc(m["display_title"])}">'
                         f'<img src="{esc(m.get("_hires") or m["thumbnail"])}" alt="" decoding="async" {"fetchpriority=high" if i == 0 else ""}>{overlay}</a>')
        stack_data = _json.dumps(
            [{"href": "/" + m["_url"], "img": m.get("_hires") or m["thumbnail"],
              "title": m["display_title"],
              "meta": f'{fmt_date_short(m["upload_date"])} \u00b7 {fmt_dur_short(m["duration_sec"])}',
              "badge": i == 0} for i, m in enumerate(stack_msgs)],
            ensure_ascii=False).replace("</", "<\\/")
        stack = (f'<div class="stack" data-stack>{"".join(reversed(cards))}'
                 f'<span class="fchip c1">{ico("list")}Scriptures used</span>'
                 f'<span class="fchip c2">{ico("book")}Prepared Transcript</span>'
                 f'<span class="fchip c3">{ico("search")}Search everything</span></div>'
                 f'<script type="application/json" id="stack-data">{stack_data}</script>')
    topic_bases = [b for b, _ in sorted(series.items(), key=lambda kv: kv[1][-1]["upload_date"], reverse=True)][:5]
    topics = "".join(f'<button type="button" class="topic" data-open-search data-q="{esc(b)}">{esc(b)}</button>' for b in topic_bases)

    slides = "".join(
        f'<img class="hs{" on" if i == 1 else ""}" src="/assets/hero-{i}.webp" alt="" width="1600" height="762" '
        + ('fetchpriority="high"' if i == 1 else 'loading="lazy"') + ' decoding="async">' for i in range(1, 7))
    hero = f"""
<section class="hero"><div class="hero-photo" aria-hidden="true" data-slides>{slides}</div><div class="hero-bg" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i></div>
<div class="wrap hero-grid">
<div class="hero-copy">
<span class="eyebrow"><span class="dot"></span>{n} message{"s" if n != 1 else ""}</span>
<h1 class="display">The Word, <em>delivered</em> in full.</h1>
<p class="lead">Every message of Apostle Borngreat Clement on Pneuma DomainTV &mdash; watch it, read it in full, and search it.</p>
<button class="hero-search" type="button" data-open-search>{ico("search")}<span>Search messages, scripture&hellip;</span><kbd>Ctrl K</kbd></button>
<div class="topics"><span>Try</span>{topics}</div>
<div class="btns"><a class="pill big p-ink" href="/{latest["_url"] if latest else ""}">Read the latest message {ico("arrow-right")}</a><a class="pill big p-glass" href="#messages">Browse all messages {ico("down")}</a></div>
</div>
{stack}
</div></section>"""

    # ---- ribbon ----
    ribbon_items = "".join(f'<span>{ico("flame")}{esc(b)}</span>' for b in list(series.keys())[:12])
    ribbon = f'<div class="ribbon" aria-hidden="true"><div class="ribbon-track">{ribbon_items}{ribbon_items}</div></div>'

    # ---- latest rail ----
    rail_cards = ""
    for m in newest[:10]:
        rail_cards += (f'<a class="rcard" href="/{m["_url"]}"><span class="rthumb"><img src="{esc(m["thumbnail"])}" alt="" loading="lazy" decoding="async">'
                       f'<span class="dur tnum">{fmt_dur_short(m["duration_sec"])}</span>'
                       f'<span class="play"><svg viewBox="0 0 24 24"><path d="M7 4.6v14.8a1 1 0 0 0 1.5.86l12-7.4a1 1 0 0 0 0-1.72l-12-7.4A1 1 0 0 0 7 4.6Z"/></svg></span></span>'
                       f'<span class="rbody"><span class="tags"><span class="badge">{esc(m["category"])}</span><span class="badge red tnum">Message {m["display_no"]:03d}</span></span>'
                       f'<h3>{esc(m["display_title"])}</h3>'
                       f'<span class="date">{ico("calendar")}{fmt_date_short(m["upload_date"])}</span>'
                       f'<span class="excerpt">{esc(m["excerpt"])}</span></span></a>')
    rail = f"""
<section class="sec" id="latest"><div class="wrap">
<div class="rh"><div><span class="tag">Fresh from the archive</span><h2 class="h2">Recently <em>added</em></h2></div>
<div class="rail-ctl"><button class="rbtn" type="button" data-rail="-1" aria-label="Scroll left">{ico("arrow-left")}</button><button class="rbtn" type="button" data-rail="1" aria-label="Scroll right">{ico("arrow-right")}</button></div></div>
</div>
<div class="rail" id="rail" tabindex="0" aria-label="Recently added messages">{rail_cards}</div>
</section>"""

    # ---- series bento ----
    tiles = ""
    featured = sorted(series.items(), key=lambda kv: kv[1][-1]["upload_date"], reverse=True)[:6]
    for i, (base, ms) in enumerate(featured):
        dates = fmt_date_short(ms[0]["upload_date"])
        if ms[-1]["upload_date"] != ms[0]["upload_date"]:
            dates += f" &ndash; {fmt_date_short(ms[-1]['upload_date'])}"
        thumbs = "".join(f'<img class="t{j + 1}" src="{esc(m["thumbnail"])}" alt="" loading="lazy" decoding="async">' for j, m in enumerate(ms[:3]))
        tiles += (f'<a class="tile tint{i % 3}{" wide" if i == 0 else ""}" href="/series#{slugify(base)}">'
                  f'<span class="tthumbs">{thumbs}</span>'
                  f'<span class="tbody"><span class="tag">Series</span><h3>{esc(base)}</h3>'
                  f'<span class="s">{len(ms)} message{"s" if len(ms) != 1 else ""} &middot; {dates}</span></span>'
                  f'<span class="tgo">{ico("arrow-up-right")}</span></a>')
    series_html = f"""
<section class="sec reveal" id="series"><div class="wrap">
<div class="rh"><div><span class="tag">Browse by series</span><h2 class="h2">Teaching <em>series</em></h2></div><a class="pill p-line" href="/series">All {len(series)} series {ico("arrow-right")}</a></div>
<div class="bento">{tiles}</div>
</div></section>""" if tiles else ""

    # ---- archive ----
    archive = f"""
<section class="sec" id="messages"><div class="wrap">
<div class="rh"><div><span class="tag">The archive</span><h2 class="h2">All <em>messages</em></h2><p class="sec-lead">Every message in full &mdash; newest first. Filter it, sort it, or open the full-text search with <kbd>Ctrl K</kbd>.</p></div><span id="count" class="count tnum" aria-live="polite"></span></div>
<div class="toolbar" role="search">
<div class="search">{ico("search")}<label class="sr-only" for="q">Search messages</label><input type="search" id="q" placeholder="Filter by title, topic or category" autocomplete="off"></div>
<div class="tool-row">
<div class="chips" id="cats" role="group" aria-label="Filter messages">{chips}</div>
<div class="tool-right"><div class="sortbox"><label for="sort">Sort</label><select id="sort"><option value="newest">Newest first</option><option value="oldest">Oldest first</option><option value="longest">Longest first</option></select></div>
<div class="viewbox" role="group" aria-label="Layout"><button type="button" data-view="list" aria-label="List layout" aria-pressed="true">{ico("rows")}</button><button type="button" data-view="grid" aria-label="Grid layout" aria-pressed="false">{ico("grid")}</button></div></div>
</div></div>
<div class="bloglist" id="list"></div>
<div class="empty" id="empty" hidden><h3>No messages match that search</h3><p>Try a different word, or choose another filter.</p></div>
<nav class="pager" id="pager" aria-label="Pagination"></nav>
</div></section>"""

    # ---- title index: every message title, direct links ----
    trows = "".join(
        f'<a class="trow" href="/{m["_url"]}"><span class="tno tnum">{m["display_no"]:03d}</span>'
        f'<span class="ttitle">{esc(m["display_title"])}</span>'
        f'<span class="tdate">{fmt_date_short(m["upload_date"])}</span></a>'
        for m in newest)
    title_index = f"""
<section class="sec reveal" id="index"><div class="wrap">
<div class="rh"><div><span class="tag">Message index</span><h2 class="h2">Every message, by <em>title</em></h2><p class="sec-lead">All {n} titles, newest first &mdash; tap any title to open the message.</p></div></div>
<nav class="tindex" aria-label="All message titles">{trows}</nav>
</div></section>"""

    preacher_html = f"""
<section class="sec reveal"><div class="wrap"><div class="split2">
<div class="arch"><img src="/assets/apostle-borngreat.jpg" alt="Apostle Borngreat Clement preaching" width="480" height="520" loading="lazy"><span class="arch-chip">{ico("flame")}Apostle Borngreat Clement</span></div>
<div class="txt"><span class="tag">About Apostle Borngreat Clement</span><h2 class="h2">Apostle Borngreat <em>Clement</em></h2>
<p>Apostle Borngreat Boniface Clement is the Founder and President of Pneuma Domain Ministry International, headquartered in Enugu State. His messages on Pneuma DomainTV &mdash; Sunday services, Healing &amp; Prophetic meetings, the Higher Realm Apostolic Network and the Gym-Tonguing conferences &mdash; are available here in full, newest first, preaching only.</p>
<div class="btns"><a class="pill big p-ink" href="/preacher">About the preacher {ico("arrow-right")}</a><a class="pill big p-line" href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">Watch on YouTube {ico("arrow-up-right")}</a></div></div>
</div></div></section>"""

    ministry = f"""
<section class="sec reveal"><div class="wrap">
<div class="rh"><div><span class="tag">Ministries</span><h2 class="h2">Pneuma Domain <em>Ministry</em></h2></div></div>
<div class="series-grid">
<a class="mcard" href="{MINISTRY}" target="_blank" rel="noopener noreferrer"><span class="tag">The church</span><h3>Pneuma Domain Ministry</h3><span class="s">Host church in Nsukka &mdash; home of the Gym-Tonguing conferences and the messages in this archive.</span><span class="readmore">Visit the ministry {ico("arrow-right")}</span></a>
<a class="mcard" href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer"><span class="tag">The channel</span><h3>Pneuma DomainTV</h3><span class="s">Watch every message on YouTube &mdash; Sunday services, Healing &amp; Prophetic meetings, HIRAN and more.</span><span class="readmore">Open YouTube {ico("arrow-up-right")}</span></a>
<div class="mcard"><span class="tag">The conference</span><h3>Gym-Tonguing Conference 2026</h3><span class="s">7&ndash;10 December 2026, Salem City, Nsukka &mdash; the culmination of 40 days of Gym-Tonguing prayer.</span></div>
</div></div></section>"""

    cta = f"""
<section class="sec"><div class="wrap"><div class="cta reveal"><i class="co1" aria-hidden="true"></i><i class="co2" aria-hidden="true"></i>
<div><span class="tag">Pneuma DomainTV</span><h2 class="h2">Watch every message on <em>YouTube</em></h2><p>Every message sits beside its video. The full channel is always there when you want to watch.</p></div>
<a class="pill big p-white" href="{YT_CHANNEL}" target="_blank" rel="noopener noreferrer">Open the channel {ico("arrow-up-right")}</a>
</div></div></section>"""

    return f"""{hero}{ribbon}{rail}{series_html}{archive}{title_index}{preacher_html}{ministry}{cta}
<script id="messages-data" type="application/json">{data_json}</script>"""


def about_page(n):
    return f"""
<section class="phero"><div class="wrap"><div class="copy">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Messages</a>{ico("chevron")}<span>How it works</span></nav>
<h1 class="display sm">How this archive <em>works</em></h1>
<p class="lead">{n} message{'s' if n != 1 else ''} in the archive so far, each one faithful to the preaching.</p>
</div></div></section>
<section class="sec"><div class="wrap">
<div class="panel">{rules_list()}</div>
<div style="max-width:620px;margin-top:13px">{note_box()}</div>
<a class="back" href="/">{ico("arrow-left")} Back to all messages</a>
</div></section>"""


def not_found_page():
    return f"""
<section class="phero"><div class="wrap"><div class="copy"><span class="tag">404</span><h1 class="display sm">That page could not be <em>found</em></h1><p class="lead">The message you are looking for may have moved, or has not been published yet.</p>
<div class="btns"><a class="pill big p-ink" href="/">Back to all messages {ico("arrow-right")}</a><button class="pill big p-line" type="button" data-open-search>{ico("search")} Search messages</button></div></div></div></section>"""


# ---- Prepared Transcript (sermon.md) rendering ----
# Sermon format (user's approved samples, 2026-12-17): plain-text
# markdown-ish sermon — CAPS title line, main verse line
# `Reference - "verse"`, intro paragraphs, CAPS section headings,
# numbered points `1. Point Title` followed by indented
# `- Reference - "verse"` then `- explanation`, closing + PRAYER.
_VERSE_RE = re.compile(
    r'^((?:\d\s)?[A-Z][A-Za-z]+(?:\s(?:of\s)?[A-Z][A-Za-z]+)?\s\d+:\d+'
    r'(?:\s*[-\u2013]\s*(?:\d+:)?\d+)?(?:,\s*\d+(?:\s*[-\u2013]\s*\d+)?)*)'
    r'\s+-\s+["\u201c](.+)["\u201d]$', re.S)
_CAPS_RE = re.compile(r"^[A-Z0-9][A-Z0-9 ,.'\u2019\-\u2013:;!?()&/]*$")
# Q&A convention (user instruction 2026-12-17): under a QUESTIONS AND
# ANSWERS heading in sermon.md, each pair is written
#   Question: <question text>
#   Answer (Name): <answer text>     (name optional: "Answer: ...")
# and rendered as a numbered, styled block. Same Question:/Answer:
# lines in the Raw Transcript get the same treatment.
_Q_RE = re.compile(r"^Question(?:\s+(\d+))?\s*:\s*(.+)$", re.S)
_A_RE = re.compile(r"^Answer(?:\s*\(([^)]+)\))?\s*:\s*(.+)$", re.S)


def _inline(text):
    """Escape, then **bold** / *italic* (no literal markdown survives)."""
    s = esc(text.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)
    return s.replace("**", "")


def _is_caps_heading(line):
    s = line.strip()
    letters = [c for c in s if c.isalpha()]
    return (3 <= len(s) <= 90 and len(letters) >= 3
            and all(c.isupper() for c in letters) and bool(_CAPS_RE.match(s)))


def _sermon_html(sermon, e):
    """Formatted HTML for the Prepared Transcript: sermon header block
    (Title / Teacher / Texts from sermon.md, falling back to the
    manifest title/speaker), then the sermon body. Every text block
    carries an spN id + paragraph anchor so find-in-message, text
    size and paragraph links work exactly as in Raw Transcript."""
    header = sermon.get("header") or {}
    title = header.get("title") or e["display_title"]
    teacher = header.get("teacher") or e["speaker"]
    texts = header.get("texts") or ""
    rows = f'<div><dt>Teacher</dt><dd>{esc(teacher)}</dd></div>'
    if texts:
        rows += f'<div><dt>Texts</dt><dd>{esc(texts)}</dd></div>'
    out = [f'<div class="sermon-head"><div class="sermon-head-title">{esc(title)}</div>'
           f'<dl class="sermon-head-meta">{rows}</dl></div>']
    n = [0]

    def anchor():
        n[0] += 1
        return n[0], (f'<button type="button" class="panchor" data-anchor="sp{n[0]}" '
                      f'aria-label="Copy link to paragraph {n[0]}">{ico("link")}</button>')

    def verse_block(ref, verse):
        i, a = anchor()
        return (f'<blockquote class="sermon-verse" id="sp{i}">'
                f'<span class="verse-ref">{esc(ref.strip())}</span> '
                f'&ldquo;{_inline(verse.strip())}&rdquo;{a}</blockquote>')

    def para_block(text, cls=""):
        text = text.strip()
        m = _VERSE_RE.match(text)
        if m:
            return verse_block(m.group(1), m.group(2))
        i, a = anchor()
        return f'<p id="sp{i}"{f" class=\"{cls}\"" if cls else ""}>{_inline(text)}{a}</p>'

    first_block = True
    in_qa = False       # inside QUESTIONS AND ANSWERS section
    qa_no = 0
    blocks = [b for b in re.split(r"\n\s*\n", sermon["body"]) if b.strip()]
    bi = 0
    while bi < len(blocks):
        block = blocks[bi]
        bi += 1
        lines = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
        if not lines:
            continue
        first = lines[0].strip()
        # markdown heading (## ...) or CAPS heading / sermon title
        md_h = re.match(r"^#{1,6}\s+(.*)$", first)
        if len(lines) == 1 and (md_h or _is_caps_heading(first)):
            text = (md_h.group(1) if md_h else first).strip().strip("*").strip()
            i, a = anchor()
            cls = "sermon-title" if first_block else "sermon-h"
            out.append(f'<h3 class="{cls}" id="sp{i}">{_inline(text)}{a}</h3>')
            in_qa = text.strip().upper().startswith("QUESTIONS AND ANSWERS")
            first_block = False
            continue
        first_block = False
        # Q&A pair inside QUESTIONS AND ANSWERS: styled numbered block.
        # Question and Answer may share one block (consecutive lines)
        # or sit in separate blocks; answer continuation paragraphs
        # that follow are folded into the answer until the next
        # question or heading.
        qm = _Q_RE.match(first) if in_qa else None
        if qm:
            qa_no += 1
            qtext = qm.group(2).strip()
            answers = []  # list of (name, [paragraphs])
            rest = lines[1:]
            # consume following blocks while they are Answer/continuation
            while True:
                if rest:
                    joined = " ".join(ln.strip() for ln in rest)
                    am = _A_RE.match(joined)
                    if am:
                        answers.append((am.group(1), [am.group(2).strip()]))
                    elif answers:
                        answers[-1][1].append(joined)
                    else:
                        answers.append((None, [joined]))
                    rest = []
                if bi >= len(blocks):
                    break
                nlines = [ln.strip() for ln in blocks[bi].strip().splitlines() if ln.strip()]
                if not nlines:
                    bi += 1
                    continue
                nfirst = nlines[0]
                if _Q_RE.match(nfirst) or _is_caps_heading(nfirst) or re.match(r"^#{1,6}\s", nfirst):
                    break
                rest = nlines
                bi += 1
            i, a = anchor()
            item = [f'<div class="qa-item" id="sp{i}">'
                    f'<p class="qa-q"><span class="qa-q-label">Question {qa_no}</span> '
                    f'{_inline(qtext)}{a}</p>']
            for name, paras_a in answers:
                label = f"Answer &mdash; {esc(name.strip())}" if name else "Answer"
                item.append(f'<div class="qa-a"><span class="qa-a-label">{label}</span>')
                for pa in paras_a:
                    item.append(f'<p>{_inline(pa)}</p>')
                item.append('</div>')
            item.append('</div>')
            out.append("".join(item))
            continue
        # numbered point: "1. Point Title" + indented "- ..." lines
        pm = re.match(r"^(\d+)\.\s+(.+)$", first)
        if pm and len(pm.group(2)) <= 110 and (len(lines) > 1 or len(pm.group(2)) <= 70):
            i, a = anchor()
            out.append(f'<h4 class="sermon-point" id="sp{i}">'
                       f'<span class="point-no">{pm.group(1)}.</span> '
                       f'{_inline(pm.group(2).strip())}{a}</h4>')
            items = []
            for ln in lines[1:]:
                s = ln.strip()
                if s.startswith("- "):
                    items.append(s[2:].strip())
                elif items:
                    items[-1] += " " + s
                else:
                    items.append(s)
            for item in items:
                out.append(para_block(item, "sermon-expl"))
            continue
        # bullet block: every line a "- ..." item
        if all(ln.strip().startswith("- ") for ln in lines):
            for ln in lines:
                out.append(para_block(ln.strip()[2:], "sermon-expl"))
            continue
        # quoted block ("> ...")
        if all(ln.strip().startswith(">") for ln in lines):
            text = " ".join(ln.strip().lstrip(">").strip() for ln in lines)
            out.append(para_block(text))
            continue
        # ordinary paragraph (join wrapped lines; a lone verse line
        # is styled as a verse by para_block)
        out.append(para_block(" ".join(ln.strip() for ln in lines)))
    return "".join(out)


def detail_page(e, prev_e, next_e, fmt_date, fmt_dur, fmt_dur_short):
    def _paras_html(paras, prefix):
        # Raw Transcript Q&A (user instruction 2026-12-17): Question:/
        # Answer (Name): paragraphs get the same organised styling as
        # the Prepared Transcript — numbered question card, labelled
        # answer, continuation paragraphs indented under the answer.
        out = []
        qa_no = 0
        in_answer = False
        for i, p in enumerate(paras):
            anchor_btn = (f'<button type="button" class="panchor" data-anchor="{prefix}{i + 1}" '
                          f'aria-label="Copy link to paragraph {i + 1}">{ico("link")}</button>')
            qm = _Q_RE.match(p.strip())
            am = _A_RE.match(p.strip())
            if qm:
                qa_no += 1
                in_answer = False
                out.append(f'<div class="qa-item qa-raw" id="{prefix}{i + 1}">'
                           f'<p class="qa-q"><span class="qa-q-label">Question {qa_no}</span> '
                           f'{esc(qm.group(2).strip())}{anchor_btn}</p></div>')
            elif am:
                in_answer = True
                label = f"Answer &mdash; {esc(am.group(1).strip())}" if am.group(1) else "Answer"
                out.append(f'<div class="qa-a qa-raw-a" id="{prefix}{i + 1}">'
                           f'<span class="qa-a-label">{label}</span>'
                           f'<p>{esc(am.group(2).strip())}{anchor_btn}</p></div>')
            elif in_answer and not re.match(r"^[A-Z][A-Za-z .'-]{2,40}:\s", p.strip()):
                out.append(f'<p class="qa-cont" id="{prefix}{i + 1}">{esc(p)}{anchor_btn}</p>')
            else:
                in_answer = False
                out.append(f'<p id="{prefix}{i + 1}">{esc(p)}{anchor_btn}</p>')
        return "".join(out)
    paras = _paras_html(e["_paras"], "p")
    sermon = e.get("_sermon")
    # Prepared Transcript (user instruction 2026-12-17): the complete
    # sermon prepared for teaching, shown by DEFAULT when sermon.md
    # exists; Raw Transcript stays one tap away. Messages without
    # a sermon yet show Raw Transcript only, with no toggle (the
    # old refined.txt is never shown).
    if sermon:
        msg_label = "Prepared Transcript"
        toggle = ('<div class="view-toggle" role="group" aria-label="Choose message version">'
                  '<span class="view-toggle-thumb" aria-hidden="true"></span>'
                  '<button type="button" data-view-msg="prepared" aria-pressed="true">Prepared Transcript</button>'
                  '<button type="button" data-view-msg="full" aria-pressed="false">Raw Transcript</button></div>'
                  '<p class="view-note" id="view-note">The complete sermon prepared for teaching. Switch to the Raw Transcript for the complete text exactly as preached.</p>')
        prose_html = (f'<div class="prose" id="prose-prepared">{_sermon_html(sermon, e)}</div>'
                      f'<div class="prose" id="prose" hidden>{paras}</div>')
        end_note = ("The Prepared Transcript is the complete sermon prepared for teaching. "
                    "The Raw Transcript is the complete text exactly as preached, "
                    "proofread sentence by sentence; words that could not be recovered are marked [unclear].")
    else:
        msg_label = "Raw Transcript"
        toggle = ""
        prose_html = f'<div class="prose" id="prose">{paras}</div>'
        end_note = ("The complete text exactly as preached, proofread and corrected "
                    "sentence by sentence against the recording. "
                    "Words that could not be recovered are marked [unclear].")
    prev_l = (f'<a href="/{prev_e["_url"]}"><small>{ico("arrow-left")}Previous message</small><b>{esc(prev_e["display_title"])}</b></a>' if prev_e else "")
    next_l = (f'<a class="next" href="/{next_e["_url"]}"><small>Next message{ico("arrow-right")}</small><b>{esc(next_e["display_title"])}</b></a>' if next_e else "")
    pn = f'<div class="pn">{prev_l}{next_l}</div>' if (prev_l or next_l) else ""
    yt = e["youtube_url"]
    toc = (f'<li><a href="#video" data-toc="video">{ico("video")}Watch</a></li>'
           f'<li><a href="#msg-body" data-toc="msg-body">{ico("book")}<span id="toc-msg-label">{msg_label}</span></a></li>')
    return f"""
<div class="progress" id="progress" aria-hidden="true"></div>
<section class="dh"><div class="hero-bg" aria-hidden="true"><i class="o1"></i><i class="o2"></i></div><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Messages</a>{ico("chevron")}<span>{esc(e['display_title'])}</span></nav>
<div class="copy">
<div class="tags"><span class="badge">{esc(e['category'])}</span><span class="badge red tnum">Message {e['display_no']:03d}</span></div>
<h1 class="display sm dtitle">{esc(e['display_title'])}</h1>
<div class="date">{ico("calendar")}{fmt_date(e['upload_date'])}</div>
<div class="meta"><span>{ico("user")}{esc(e['speaker'])}</span><span class="tnum">{ico("clock")}{fmt_dur(e['duration_sec'])}</span><span>{ico("flame")}{esc(e['category'])}</span><span class="tnum">{ico("book")}{e['_read']} min read</span></div>
</div></div></section>

<div class="wrap"><div class="d-layout">
<article class="d-main">
<div class="player" id="video"><iframe src="https://www.youtube.com/embed/{e['video_id']}" title="{esc(e['display_title'])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<div class="mobile-tools"><a href="{yt}" target="_blank" rel="noopener noreferrer">{ico("external")}YouTube</a><button type="button" data-copy-link>{ico("link")}Copy link</button></div>

<section class="block" id="msg-body"><div class="block-head"><div><span class="tag">Section 01</span><h2 id="msg-heading">{msg_label}</h2></div></div>
{toggle}
<div class="reader-tools" id="rtools" role="toolbar" aria-label="Reading tools">
<div class="find">{ico("search")}<input id="find" type="search" placeholder="Find in this message" autocomplete="off" aria-label="Find in this message"><span class="find-n tnum" id="find-n" aria-live="polite"></span><button type="button" id="find-prev" aria-label="Previous match">{ico("up")}</button><button type="button" id="find-next" aria-label="Next match">{ico("down")}</button></div>
<div class="rt-right"><button type="button" data-size="down" aria-label="Smaller text" class="sm">A</button><button type="button" data-size="up" aria-label="Larger text" class="lg">A</button></div>
</div>
<div class="reader">{prose_html}
<div class="reader-end">{ico("info")}<span>{end_note}</span></div></div></section>
{pn}
<a class="back" href="/">{ico("arrow-left")} Back to all messages</a>
</article>
<aside class="d-aside" aria-label="Message tools"><div class="aside-in">
<div class="panel side"><h4>On this page</h4><ul class="toc">{toc}</ul><div class="meter" aria-hidden="true"><i id="meter"></i></div></div>
<div class="panel side"><h4>Details</h4><dl class="kv"><div><dt>Preacher</dt><dd>{esc(e['speaker'])}</dd></div><div><dt>Length</dt><dd class="tnum">{fmt_dur_short(e['duration_sec'])}</dd></div><div><dt>Preaching</dt><dd class="tnum">{e['preaching_start']} &ndash; {e['preaching_end']}</dd></div><div><dt>Reading</dt><dd class="tnum">{e['_read']} min</dd></div></dl></div>
<div class="side-actions"><button type="button" class="pill p-line" data-copy-link>{ico("link")}Copy link</button><button type="button" class="pill p-line" data-share>{ico("share")}Share</button></div>
<a class="pill big p-ink" style="width:100%" href="{yt}" target="_blank" rel="noopener noreferrer">{ico("video")}Watch on YouTube</a>
</div></aside>
</div></div>"""
