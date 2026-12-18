#!/usr/bin/env python3
"""Build the Pneuma DomainTV transcription archive into dist/.

PERMANENT SYSTEM (user instruction):
- The public site shows ONLY transcribed messages. Nothing untranscribed
  appears anywhere on it: no queued list, no counts of untranscribed videos,
  no "coming soon" titles, no stats boxes.
- Source of truth is transcribed.json (a manifest of transcribed messages,
  oldest first). Each entry points at:
    transcripts/queue-NNN/transcript.txt  (cleaned preaching-only text;
        first block is a metadata header, body follows the first blank line)
    transcripts/queue-NNN/sermon.md       (optional, added 2026-12-17:
        the Prepared Transcript — a complete sermon prepared for teaching
        from the full transcript, in the user's sermon format. Starts
        with Title:/Teacher:/Texts: header lines, then the sermon body.
        Shown by DEFAULT when present; messages without one show the
        Raw Transcript only, with no toggle.)
    transcripts/queue-NNN/points.md       (numbered points, a
        "Scripture references" list, and a "Key quotes" section.
        Working/search data only — no points section is rendered on
        message pages since 2026-12-17.)
    transcripts/queue-NNN/scriptures.md   (optional, added 2026-12-12:
        every scripture used in the teaching, as "## Book C:V" entries with
        the complete verse text in "> " lines, then what the verse is
        talking about from the preacher's own explanation. Verse text is
        King James Version via site/verse_lookup.py. These are gathered
        onto the SEPARATE /scriptures.html page (Apostle Borngreat's
        messages only, grouped by book) — never rendered inside the
        message pages, per the user's correction the same day.)
- To publish a new batch: add its entries to transcribed.json, drop the
  transcript.txt + points.md files in place, run this script, push to
  GitHub FIRST, then deploy dist/ to Cloudflare Pages.
- The full channel queue (queue.json / queue_repaired.json) is working data
  only. It is NEVER rendered on the public site.

Layout:
  site/build.py       this script: data in, files out
  site/templates.py   HTML for every page
  site/static/        style.css, index.js, reader.js  ->  dist/assets/
"""
import hashlib, html, json, os, re, shutil, urllib.request
from datetime import date

import templates as T

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
DIST = os.path.join(BASE, "dist")
STATIC = os.path.join(HERE, "static")
MANIFEST = os.path.join(BASE, "transcribed.json")


def slugify(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return re.sub(r"-+", "-", s)[:60].strip("-") or "message"


def fmt_date(iso):
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%d %B %Y").lstrip("0")


def fmt_dur(sec):
    h, rest = divmod(sec, 3600)
    mm, ss = divmod(rest, 60)
    return f"{h}:{mm:02d}:{ss:02d}" if h else f"{mm}:{ss:02d}"


def fmt_dur_short(sec):
    h, rest = divmod(sec, 3600)
    mm = rest // 60
    return f"{h}h {mm:02d}m" if h else f"{mm} min"


def read_transcript(rel):
    text = open(os.path.join(BASE, rel), encoding="utf-8").read()
    parts = text.split("\n\n", 1)  # the header block ends at the first blank line
    body = parts[1] if len(parts) > 1 else text
    # Bracketed editorial notes about how the text was prepared are never published.
    body = re.sub(r"\s*\[[^\]]*(?:whisper|caption|transcri|condensed here)[^\]]*\]", "", body, flags=re.I)
    return [p.strip() for p in body.split("\n\n") if p.strip()]


def read_sermon(transcript_rel):
    """sermon.md beside transcript.txt (user instruction 2026-12-17):
    the Prepared Transcript — a complete sermon prepared for teaching from
    the full transcript, in the user's sermon format (CAPS title and
    section headings, main verse line, numbered points each with its
    verse and explanation, closing and PRAYER). The file starts with
    header lines exactly:
        Title: ...
        Teacher: ...
        Texts: ...
    followed by a blank line and the sermon body. Returns
    {"header": {title, teacher, texts}, "body": str}, or None when the
    file is absent or trivial, so the page then shows the Message As
    Preached only (no toggle). The old refined.txt is never read."""
    path = os.path.join(BASE, os.path.dirname(transcript_rel), "sermon.md")
    if not os.path.exists(path):
        return None
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"\s*\[[^\]]*(?:whisper|caption|transcri|condensed here)[^\]]*\]", "", text, flags=re.I)
    header, lines = {}, text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^(Title|Teacher|Texts):\s*(.*)$", lines[i].strip())
        if not m:
            break
        header[m.group(1).lower()] = m.group(2).strip()
        i += 1
    body = "\n".join(lines[i:]).strip() if header else text.strip()
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    if len(paras) <= 5 or sum(len(p.split()) for p in paras) < 100:
        return None
    return {"header": header, "body": body}


def read_points(rel):
    """points.md: '## Points' numbered lines, '## Scripture...' bullets, '## Key quotes' bullets."""
    text = open(os.path.join(BASE, rel), encoding="utf-8").read()
    points, quotes, scripture = [], [], []
    section = None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            h = s[3:].lower()
            section = "points" if h.startswith("points") else "scripture" if "scripture" in h else "quotes" if "quote" in h else None
            continue
        if section == "points":
            m = re.match(r"^\d+\.\s+(.*)$", s)
            if m:
                points.append(m.group(1).strip())
            elif s.startswith("- "):
                points.append(s[2:].strip())
        elif section == "scripture" and s.startswith("- "):
            scripture.append(s[2:].strip())
        elif section == "quotes" and s.startswith("- "):
            quotes.append(s[2:].strip().strip('"\u201c\u201d').strip())
    # Editorial notes about how a message was prepared never belong on the public site.
    _scrub = lambda x: re.sub(r"\s*\([^)]*(?:transcri|whisper|caption)[^)]*\)", "", x, flags=re.I).strip()
    points, quotes, scripture = [_scrub(x) for x in points], [_scrub(x) for x in quotes], [_scrub(x) for x in scripture]
    return points, quotes, scripture


def read_scriptures(points_rel):
    """scriptures.md beside points.md: '## Book C:V' entries, '> ' verse
    lines (complete KJV text), then explanation paragraphs. Returns a list
    of {ref, verse, note} dicts, or [] when the file does not exist yet."""
    path = os.path.join(BASE, os.path.dirname(points_rel), "scriptures.md")
    if not os.path.exists(path):
        return []
    entries, cur = [], None
    for line in open(path, encoding="utf-8").read().splitlines():
        s = line.strip()
        if s.startswith("## "):
            cur = {"ref": s[3:].strip(), "verse_lines": [], "note_lines": []}
            entries.append(cur)
        elif cur is None or s.startswith("# "):
            continue
        elif s.startswith(">"):
            cur["verse_lines"].append(s.lstrip(">").strip())
        elif s:
            cur["note_lines"].append(s)
    out = []
    for e in entries:
        verse = " ".join(e["verse_lines"]).strip()
        note = " ".join(e["note_lines"]).strip()
        note = re.sub(r"^\*\*[^*]+:\*\*\s*", "", note)  # drop a bold label; template adds its own
        if e["ref"] and verse:
            out.append({"ref": e["ref"], "verse": verse, "note": note})
    return out


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    manifest = json.load(open(MANIFEST, encoding="utf-8"))
    # Display order is chronological (oldest first, site shows newest
    # first). queue_no is that order except for a message found late:
    # queue 865 (IGC Day 4, 10 Dec 2026) was only discovered on
    # 2026-12-18, after the 13-17 Dec messages, so it carries
    # sort_key 860.5 to sit in its date place (user correction
    # 2026-12-18: it must not come first). Any future late-found
    # older message gets a sort_key the same way.
    messages = sorted(manifest["messages"],
                      key=lambda e: e.get("sort_key", e["queue_no"]))
    # Public display numbers (user instruction 2026-12-14: "Renumber the
    # index 797 down to 1 so it tallies"): sequential in published order,
    # oldest published = 1, newest = total count, so the top number always
    # equals the message count. queue_no stays internal (URLs, files,
    # tracking) — some queues are unpublished (no teaching / blocked), so
    # queue numbers have gaps and do not tally with the count.
    for i, e in enumerate(messages, 1):
        e["display_no"] = i
    for e in messages:
        e["_slug"] = f"{e['queue_no']:03d}-{slugify(e['display_title'])}"
        e["_file"] = f"messages/{e['_slug']}.html"
        e["_url"] = f"messages/{e['_slug']}"  # Cloudflare 308-redirects .html -> clean URL; canonical/sitemap/links must use clean
        e["_paras"] = read_transcript(e["transcript_file"])
        e["_sermon"] = read_sermon(e["transcript_file"])
        e["_points"], e["_quotes"], e["_scripture"] = read_points(e["points_file"])
        e["_scriptures"] = read_scriptures(e["points_file"])
        e["_words"] = sum(len(p.split()) for p in e["_paras"])
        e["_read"] = max(1, round(e["_words"] / 220))
        assert e["_points"], f"no points for queue {e['queue_no']}"
        assert len(e["_paras"]) > 5, f"transcript too short for queue {e['queue_no']}"

    # ---- thumbnails: keep the original YouTube thumbnail when it is
    # correct/unique; use a frame from inside the video ONLY when the
    # YouTube thumbnail is the same image as another message's (shared,
    # e.g. the "MIGHTY SUPPLY 2026" run) or missing/a placeholder.
    # User instructions 2026-12-13: "Use different images from the videos
    # for the thumbnails. Let no post have the same image." corrected the
    # same day: "You'd have left the ones that correct thumbnails just like
    # these above and only change the ones with same thumbnails." /
    # "Check other videos that have correct thumbnails from YouTube."
    # site/make_thumbs.py checks every message, writes thumbs/shared.json
    # (shared queue numbers) + thumbs/yt-thumb-hashes.json, and extracts
    # thumbs/queue-NNN.jpg frames for shared/missing queues only. ----
    try:
        shared_queues = set(json.load(open(os.path.join(BASE, "thumbs", "shared.json"))))
    except Exception:
        shared_queues = set()
    try:
        yt_hashes = json.load(open(os.path.join(BASE, "thumbs", "yt-thumb-hashes.json")))
    except Exception:
        yt_hashes = {}
    for e in messages:
        e["_yt_thumbnail"] = e["thumbnail"]
        yt_status = yt_hashes.get(e["video_id"], {}).get("status")
        needs_frame = (e["queue_no"] in shared_queues
                       or yt_status in ("missing", "placeholder", "error"))
        if needs_frame and os.path.exists(
                os.path.join(BASE, "thumbs", f"queue-{e['queue_no']:03d}.jpg")):
            e["thumbnail"] = f"/assets/thumbs/queue-{e['queue_no']:03d}.jpg"
    abs_thumb = lambda e: (T.SITE_URL + e["thumbnail"]) if e["thumbnail"].startswith("/") else e["thumbnail"]

    # ---- hero thumbnails: local frame when present; otherwise probe which
    # YouTube size actually exists. A missing size returns HTTP 404 WITH a
    # grey placeholder image body, which browsers happily render, so the
    # size must be verified, never guessed. ----
    cache_path = os.path.join(BASE, "thumb-cache.json")
    try:
        thumb_cache = json.load(open(cache_path, encoding="utf-8"))
    except Exception:
        thumb_cache = {}
    for e in messages[-8:]:
        if e["thumbnail"].startswith("/assets/thumbs/"):
            e["_hires"] = e["thumbnail"]
            continue
        vid = e["video_id"]
        if vid not in thumb_cache:
            chosen = e["thumbnail"]
            for size in ("maxresdefault", "sddefault", "hqdefault"):
                url = f"https://i.ytimg.com/vi/{vid}/{size}.jpg"
                try:
                    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=10) as r:
                        if r.status == 200:
                            chosen = url
                            break
                except Exception:
                    continue
            thumb_cache[vid] = chosen
        e["_hires"] = thumb_cache[vid]
    json.dump(thumb_cache, open(cache_path, "w", encoding="utf-8"), indent=1)

    os.makedirs(os.path.join(DIST, "messages"), exist_ok=True)
    keep = {e["_file"] for e in messages}  # delete stale detail pages
    for name in os.listdir(os.path.join(DIST, "messages")):
        if f"messages/{name}" not in keep:
            os.remove(os.path.join(DIST, "messages", name))
            print("removed stale detail page:", name)

    # ---- static assets (versioned by content hash) ----
    assets = os.path.join(DIST, "assets")
    shutil.rmtree(assets, ignore_errors=True)
    shutil.copytree(STATIC, assets)
    # local thumbnail frames (see above); only queues actually using one ship
    thumbs_out = os.path.join(assets, "thumbs")
    os.makedirs(thumbs_out, exist_ok=True)
    for e in messages:
        if not e["thumbnail"].startswith("/assets/thumbs/"):
            continue
        src = os.path.join(BASE, "thumbs", f"queue-{e['queue_no']:03d}.jpg")
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(thumbs_out, f"queue-{e['queue_no']:03d}.jpg"))
    v = hashlib.md5(b"".join(open(os.path.join(assets, n), "rb").read()
                              for n in sorted(os.listdir(assets))
                              if os.path.isfile(os.path.join(assets, n)))).hexdigest()[:8]
    tag = lambda n: f'<script src="/assets/{n}?v={v}" defer></script>'

    # ---- messages.json: transcribed only ----
    msgs = {
        "count": len(messages),
        "messages": [
            {
                "queue_no": e["queue_no"],
                "display_no": e["display_no"],
                "video_id": e["video_id"],
                "title": e["display_title"],
                "date": e["upload_date"],
                "date_display": fmt_date(e["upload_date"]),
                "category": e["category"],
                "duration_sec": e["duration_sec"],
                "speaker": e["speaker"],
                "thumbnail": e["thumbnail"],
                "excerpt": e["excerpt"],
                "youtube_url": e["youtube_url"],
                "read_min": e["_read"],
                "detail_page": "/" + e["_url"],
            }
            for e in messages
        ],
    }
    write(os.path.join(DIST, "messages.json"), json.dumps(msgs, indent=2))
    data_inline = json.dumps(msgs, ensure_ascii=False).replace("</", "<\\/")

    # ---- search index: titles, excerpts, points text, scripture (lazy-loaded by the palette) ----
    plain = lambda t: re.sub(r"\s+", " ", t.replace("**", "")).strip()
    search = {"v": 1, "docs": [
        {"t": e["display_title"], "u": "/" + e["_url"], "d": fmt_date(e["upload_date"]),
         "x": e["excerpt"], "p": [plain(x) for x in e["_points"]],
         "s": [plain(x) for x in e["_scripture"]] + [x["ref"] for x in e["_scriptures"]]}
        for e in reversed(messages)]}
    write(os.path.join(DIST, "search.json"), json.dumps(search, ensure_ascii=False, separators=(",", ":")))

    cats = sorted({e["category"] for e in messages})
    og_image = abs_thumb(messages[-1]) if messages else None
    write(os.path.join(DIST, "index.html"), T.shell(
        "", T.index_page(messages, data_inline, cats),
        assets_v=v, scripts=tag("index.js"), current="home", og_image=og_image,
        description=("Every message of Apostle Borngreat Clement on Pneuma DomainTV, in full — "
                     "Sunday services, Healing and Prophetic meetings, HIRAN and Gym-Tonguing "
                     "teachings, with the scriptures he used."),
        json_ld={"@context": "https://schema.org", "@graph": [
            {"@type": "WebSite", "name": "Pneuma DomainTV Messages", "url": T.SITE_URL + "/",
             "inLanguage": "en-NG", "publisher": T.ORG_LD, "about": T.PERSON_LD},
            T.ORG_LD]}))

    write(os.path.join(DIST, "about.html"), T.shell(
        "How this archive works", T.about_page(len(messages)),
        assets_v=v, current="about", path="/about"))
    write(os.path.join(DIST, "series.html"), T.series_page(messages, data_inline, assets_v=v))
    write(os.path.join(DIST, "preacher.html"), T.preacher_page(messages, data_inline, assets_v=v))

    # ---- scriptures page: every scripture the Apostle used, by book ----
    BOOK_ORDER = ["Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua",
                  "Judges", "Ruth", "1 Samuel", "2 Samuel", "1 Kings", "2 Kings",
                  "1 Chronicles", "2 Chronicles", "Ezra", "Nehemiah", "Esther", "Job",
                  "Psalms", "Proverbs", "Ecclesiastes", "Song of Solomon", "Isaiah",
                  "Jeremiah", "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel",
                  "Amos", "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah",
                  "Haggai", "Zechariah", "Malachi", "Matthew", "Mark", "Luke", "John",
                  "Acts", "Romans", "1 Corinthians", "2 Corinthians", "Galatians",
                  "Ephesians", "Philippians", "Colossians", "1 Thessalonians",
                  "2 Thessalonians", "1 Timothy", "2 Timothy", "Titus", "Philemon",
                  "Hebrews", "James", "1 Peter", "2 Peter", "1 John", "2 John",
                  "3 John", "Jude", "Revelation"]
    by_ref = {}
    for e in messages:
        if "Borngreat" not in e["speaker"] or any(x in e["speaker"] for x in ("standing on behalf of", "standing in for", "Daughter of", "teaching under")):
            continue
        for s in e["_scriptures"]:
            key = re.sub(r"\s+", " ", s["ref"].strip().lower())
            entry = by_ref.setdefault(key, {"ref": s["ref"].strip(), "verse": s["verse"], "uses": []})
            entry["uses"].append({"title": e["display_title"], "file": e["_url"],
                                   "date": fmt_date(e["upload_date"]), "note": s["note"]})

    # ---- merge overlapping references so no verse repeats on the page ----
    # (user instruction 2026-12-12: Genesis 1:1, 1:1-2, 1:1-3, 1:2 ... were
    # separate cards repeating the same verse text. Overlapping ranges now
    # become ONE card covering the union, with every message's explanation.)
    import verse_lookup as VL
    _kjv = VL.load()

    def parse_ref(ref):
        m = re.match(r"^(.+?)\s+(\d+):(.+)$", ref.strip())
        if not m:
            return None
        book = m.group(1).strip()
        if book == "Psalm":
            book = "Psalms"
        ch, ivs = int(m.group(2)), []
        for part in m.group(3).split(","):
            mm = re.match(r"^(\d+)(?:\s*[-\u2013\u2014]\s*(?:(\d+):)?(\d+))?$", part.strip())
            if not mm:
                return None
            v1 = int(mm.group(1))
            ec = int(mm.group(2)) if mm.group(2) else ch
            ev = int(mm.group(3)) if mm.group(3) else v1
            ivs.append((ch, v1, ec, ev))
        return book, ivs

    _entries = []
    for _e in by_ref.values():
        _parsed = parse_ref(_e["ref"])
        if not _parsed:
            _entries.append(_e)
            continue
        _book, _ivs = _parsed
        for _iv in _ivs:
            _x = dict(_e, _book=_book, _iv=_iv, uses=list(_e["uses"]))
            _entries.append(_x)
    _entries.sort(key=lambda e: (BOOK_ORDER.index(e["_book"]) if e.get("_book") in BOOK_ORDER else 99,
                                 e.get("_iv", (0, 0, 0, 0))))
    _merged = []
    for _e in _entries:
        if "_iv" not in _e:
            _merged.append(_e)
            continue
        if (_merged and _merged[-1].get("_book") == _e["_book"]
                and _merged[-1]["_iv"][2:] >= _e["_iv"][:2]):  # shares a verse
            _cur = _merged[-1]
            _end = max(_cur["_iv"][2:], _e["_iv"][2:])
            _cur["_iv"] = (_cur["_iv"][0], _cur["_iv"][1], _end[0], _end[1])
            _cur["uses"].extend(_e["uses"])
        else:
            _merged.append(_e)
    for _e in _merged:
        if "_iv" not in _e:
            continue
        _sc, _sv, _ec, _ev = _e["_iv"]
        if (_sc, _sv) == (_ec, _ev):
            _e["ref"] = f"{_e['_book']} {_sc}:{_sv}"
        elif _sc == _ec:
            _e["ref"] = f"{_e['_book']} {_sc}:{_sv}-{_ev}"
        else:
            _e["ref"] = f"{_e['_book']} {_sc}:{_sv}-{_ec}:{_ev}"
        try:
            _name, _ch, _verses = VL.lookup(_kjv, _e["ref"])
            _e["verse"] = " ".join(txt if len(_verses) == 1 else f"{num} {txt}"
                                   for num, txt in _verses)
        except ValueError:
            pass  # keep the verse text from scriptures.md
        _by_file = {}
        for _u in _e["uses"]:
            if _u["file"] in _by_file:
                _prev = _by_file[_u["file"]]
                if _u["note"] and _u["note"] not in _prev["note"]:
                    _prev["note"] = (_prev["note"] + " " + _u["note"]).strip()
            else:
                _by_file[_u["file"]] = dict(_u)
        _e["uses"] = list(_by_file.values())

    def ref_sort(entry):
        m = re.match(r"^(.+?)\s+(\d+)(?:\s*:\s*(\d+))?", entry["ref"])
        if not m:
            return (len(BOOK_ORDER), 0, 0, entry["ref"])
        book = m.group(1).strip()
        if book == "Psalm":
            book = "Psalms"
        order = BOOK_ORDER.index(book) if book in BOOK_ORDER else len(BOOK_ORDER)
        return (order, int(m.group(2)), int(m.group(3) or 0), entry["ref"])

    groups = []
    for entry in sorted(_merged, key=ref_sort):
        m = re.match(r"^(.+?)\s+\d+", entry["ref"])
        book = m.group(1).strip() if m else "Other"
        if book == "Psalm":
            book = "Psalms"
        if groups and groups[-1][0] == book:
            groups[-1][1].append(entry)
        else:
            groups.append((book, [entry]))
    write(os.path.join(DIST, "scriptures.html"), T.scriptures_page(groups, assets_v=v))
    write(os.path.join(DIST, "404.html"), T.shell(
        "Page not found", T.not_found_page(), assets_v=v, path="/404.html", noindex=True))

    # ---- detail pages ----
    for i, e in enumerate(messages):
        prev_e = messages[i + 1] if i + 1 < len(messages) else None
        next_e = messages[i - 1] if i > 0 else None
        body = T.detail_page(e, prev_e, next_e, fmt_date, fmt_dur, fmt_dur_short)
        dur = e["duration_sec"]
        iso_dur = f"PT{dur // 3600}H{(dur % 3600) // 60}M{dur % 60}S"
        page_url = T.SITE_URL + "/" + e["_url"]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "VideoObject", "name": e["display_title"],
             "description": (e["excerpt"] or e["display_title"])[:300],
             "thumbnailUrl": [abs_thumb(e)], "uploadDate": e["upload_date"],
             "duration": iso_dur, "embedUrl": f"https://www.youtube.com/embed/{e['video_id']}",
             "contentUrl": e["youtube_url"], "url": page_url, "inLanguage": "en-NG",
             "author": {"@type": "Person", "name": e["speaker"]},
             "publisher": T.ORG_LD},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Messages", "item": T.SITE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": e["display_title"], "item": page_url}]}]}
        write(os.path.join(DIST, e["_file"]), T.shell(
            e["display_title"], body, assets_v=v, scripts=tag("reader.js"),
            description=e["excerpt"], path="/" + e["_url"], og_image=abs_thumb(e), json_ld=ld))

    # ---- robots + sitemap ----
    write(os.path.join(DIST, "_headers"),
          "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/search.json\n  Cache-Control: public, max-age=300\n")
    # Google Search Console ownership verification (property added 2026-12-12) — never remove
    write(os.path.join(DIST, "google9e5933e4a24a942a.html"),
          "google-site-verification: google9e5933e4a24a942a.html")
    write(os.path.join(DIST, "67b5ec9043d0e1aa971f039d583d3ce6.txt"), "67b5ec9043d0e1aa971f039d583d3ce6")  # IndexNow key (Bing)
    write(os.path.join(DIST, "robots.txt"), f"User-agent: *\nAllow: /\nSitemap: {T.SITE_URL}/sitemap.xml\nSitemap: {T.SITE_URL}/sitemap-external.xml\n")
    from datetime import date as _date
    today = _date.today().isoformat()
    entries = [(u, today) for u in ["/", "/series", "/scriptures", "/preacher"]]
    entries += [("/" + e["_url"], today) for e in messages]
    write(os.path.join(DIST, "sitemap.xml"),
          '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{html.escape(T.SITE_URL + u)}</loc><lastmod>{lm}</lastmod></url>\n"
                    for u, lm in entries) + "</urlset>\n")
    # User-supplied external sitemap (mysitemapgenerator, 312 URLs,
    # uploaded 2026-12-18): served alongside, never replacing, the
    # complete auto-generated sitemap.xml above.
    _ext = os.path.join(HERE, "sitemap-external.xml")
    if os.path.exists(_ext):
        shutil.copyfile(_ext, os.path.join(DIST, "sitemap-external.xml"))

    # ---- guard: the public site must never reveal how messages are prepared ----
    banned = re.compile(r"transcri|auto-?caption|faster-whisper|local whisper|whisper (?:tiny|base|small|model|renders?)", re.I)
    domain = "pdm-messages.pages.dev"
    leaks = []
    for root, _, files in os.walk(DIST):
        for fn in files:
            if fn.endswith((".html", ".json", ".js", ".css", ".xml", ".txt")):
                # The two user-approved public labels "Prepared
                # Transcript" and "Raw Transcript" (2026-12-17) are
                # allowed exactly as written; every other transcri*/
                # caption/whisper-style preparation wording still
                # fails. Ordinary sermon words like "prepared" must
                # not false-positive. The domain name is also excluded.
                text = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read().replace(domain, "")
                text = re.sub(r"Prepared Transcript|Raw Transcript", "", text)
                hit = banned.search(text)
                if hit:
                    leaks.append(f"{os.path.relpath(os.path.join(root, fn), DIST)}: ...{text[max(0, hit.start() - 40):hit.end() + 30]!r}")
    if leaks:
        raise SystemExit("PUBLIC TEXT LEAK (words that reveal how messages are prepared):\n  " + "\n  ".join(leaks[:15]))
    print(f"built {len(messages)} transcribed messages; assets v={v}")
    for e in messages:
        print(e["queue_no"], e["upload_date"], e["_file"], len(e["_paras"]), "paras,", len(e["_points"]), "points")


if __name__ == "__main__":
    main()
