#!/usr/bin/env python3
"""Build the Pneuma DomainTV transcription archive into dist/.

PERMANENT SYSTEM (from Dec 2026 redesign, user instruction):
- The public site shows ONLY transcribed messages. Nothing untranscribed
  appears anywhere on it: no queued list, no counts of untranscribed videos,
  no "coming soon" titles, no stats boxes.
- Source of truth is transcribed.json (a manifest of transcribed messages,
  oldest first). Each entry points at:
    transcripts/queue-NNN/transcript.txt  (cleaned preaching-only text;
        first block is a metadata header, body follows the first blank line)
    transcripts/queue-NNN/points.md       (Notable Points as "- " bullets,
        then a "## Key quotes" section with quoted lines)
- To publish a new batch: add its entries to transcribed.json, drop the
  transcript.txt + points.md files in place, run this script, push to
  GitHub FIRST, then deploy dist/ to Cloudflare Pages.
- The full channel queue (queue.json / queue_repaired.json, 1,360 videos)
  is working data only. It is NEVER rendered on the public site.
"""
import html, json, os, re, shutil
from datetime import date

BASE = os.path.expanduser("~/workspace/pneuma-transcripts")
DIST = os.path.join(BASE, "dist")
MANIFEST = os.path.join(BASE, "transcribed.json")
PAGE_SIZE = 10

def slugify(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return re.sub(r"-+", "-", s)[:60].strip("-") or "message"

def fmt_date(iso):
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%d %B %Y")

def fmt_dur(sec):
    h, m = divmod(sec, 3600)
    mm, ss = divmod(m, 60)
    return f"{h}:{mm:02d}:{ss:02d}" if h else f"{mm}:{ss:02d}"

def fmt_dur_short(sec):
    h, m = divmod(sec, 3600)
    mm = m // 60
    return f"{h}h {mm:02d}m" if h else f"{mm} min"

def read_transcript(rel):
    text = open(os.path.join(BASE, rel)).read()
    # header block ends at the first blank line
    parts = text.split("\n\n", 1)
    body = parts[1] if len(parts) > 1 else text
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    return paras

def read_points(rel):
    # points.md layout: "## Points" has numbered lines "1. **Title.** Body...",
    # "## Scripture references..." has "- Ref" bullets, "## Key quotes" has "- \"...\"".
    # (An earlier version only captured "- " lines, so the site showed the
    # scripture list as the Notable Points — fixed 2026-12-10.)
    import re as _re
    text = open(os.path.join(BASE, rel)).read()
    points, quotes, scripture = [], [], []
    section = None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            h = s[3:].lower()
            section = "points" if h.startswith("points") else "scripture" if "scripture" in h else "quotes" if "quote" in h else None
            continue
        if section == "points":
            m = _re.match(r"^\d+\.\s+(.*)$", s)
            if m:
                points.append(m.group(1).replace("**", "").strip())
            elif s.startswith("- "):
                points.append(s[2:].replace("**", "").strip())
        elif section == "scripture" and s.startswith("- "):
            scripture.append(s[2:].strip())
        elif section == "quotes" and s.startswith("- "):
            quotes.append(s[2:].strip('"').strip())
    return points, quotes, scripture

manifest = json.load(open(MANIFEST))
messages = sorted(manifest["messages"], key=lambda e: e["queue_no"])
for e in messages:
    e["_slug"] = f"{e['queue_no']:03d}-{slugify(e['display_title'])}"
    e["_file"] = f"messages/{e['_slug']}.html"
    e["_paras"] = read_transcript(e["transcript_file"])
    e["_points"], e["_quotes"], e["_scripture"] = read_points(e["points_file"])
    assert e["_points"], f"no points for queue {e['queue_no']}"
    assert len(e["_paras"]) > 5, f"transcript too short for queue {e['queue_no']}"

os.makedirs(DIST, exist_ok=True)
os.makedirs(os.path.join(DIST, "messages"), exist_ok=True)
# delete stale detail pages (untranscribed placeholders must not stay live)
keep = {e["_file"] for e in messages}
for name in os.listdir(os.path.join(DIST, "messages")):
    if f"messages/{name}" not in keep:
        os.remove(os.path.join(DIST, "messages", name))
        print("removed stale detail page:", name)

# ---------- messages.json: transcribed only ----------
msgs = {
    "count": len(messages),
    "messages": [
        {
            "queue_no": e["queue_no"],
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
            "detail_page": "/" + e["_file"],
        }
        for e in messages
    ],
}
with open(os.path.join(DIST, "messages.json"), "w") as f:
    json.dump(msgs, f, indent=2)

CSS = """
:root{--navy:#0B1E3A;--navy2:#12294d;--blue:#2D72B7;--blue-soft:#e8f1fa;--red:#E21D24;--ink:#1b2a41;--muted:#64748b;--line:#e6e9f0;--bg:#faf8f4;--card:#ffffff;--serif:Georgia,'Palatino Linotype','Book Antiqua','Times New Roman',serif;--sans:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:var(--sans);background:var(--bg);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px}
header.top{background:rgba(11,30,58,.97);backdrop-filter:blur(6px);color:#fff;padding:15px 0;position:sticky;top:0;z-index:20;box-shadow:0 2px 18px rgba(11,30,58,.18)}
header.top .wrap{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.logo{font-family:var(--serif);font-weight:700;font-size:19px;letter-spacing:.5px}
.logo span{color:#8fbde9}
.logo small{display:block;font-family:var(--sans);font-size:10.5px;letter-spacing:2.5px;text-transform:uppercase;color:#9db6d4;font-weight:600}
header.top nav{margin-left:auto;display:flex;gap:22px;font-size:14.5px;font-weight:600}
header.top nav a{color:#dbe7f5}
header.top nav a:hover{color:#fff}
.hero{background:radial-gradient(900px 320px at 85% -10%,rgba(45,114,183,.55),transparent 60%),radial-gradient(700px 300px at 0% 110%,rgba(226,29,36,.28),transparent 55%),linear-gradient(160deg,#0B1E3A 0%,#123a6b 62%,#1d4e89 100%);color:#fff;padding:72px 0 60px}
.eyebrow{font-size:12px;letter-spacing:3px;text-transform:uppercase;color:#9fc3e8;font-weight:700}
.hero h1{font-family:var(--serif);font-size:clamp(34px,6.5vw,58px);line-height:1.08;font-weight:700;margin-top:16px;max-width:820px}
.hero h1 em{font-style:italic;color:#ff7a7e}
.hero p.sub{margin-top:18px;font-size:18px;line-height:1.6;color:#d5e4f5;max-width:640px}
.count-pill{display:inline-flex;align-items:center;gap:9px;margin-top:28px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:10px 20px;font-size:15px;font-weight:600}
.count-pill b{font-family:var(--serif);font-size:21px;color:#fff}
.count-pill .dot{width:8px;height:8px;border-radius:50%;background:#ff5b60;display:inline-block}
section{padding:34px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px;box-shadow:0 6px 24px rgba(11,30,58,.06)}
h2{font-family:var(--serif);font-size:26px;color:var(--navy);margin-bottom:8px}
.muted{color:var(--muted);font-size:14.5px}
.controls{display:flex;flex-direction:column;gap:14px}
.controls input[type=search]{width:100%;padding:14px 18px;border:1.5px solid var(--line);border-radius:999px;font-size:16px;font-family:var(--sans);background:#fff}
.controls input[type=search]:focus{outline:none;border-color:var(--blue);box-shadow:0 0 0 3px rgba(45,114,183,.15)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1.5px solid var(--blue);background:#fff;color:var(--blue);border-radius:999px;padding:8px 15px;font-size:13.5px;font-weight:700;cursor:pointer;font-family:var(--sans)}
.chip.active{background:var(--blue);color:#fff}
#count{font-size:14px;color:var(--muted);font-weight:600}
.bloglist{display:grid;gap:22px;margin-top:22px}
.post{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 6px 24px rgba(11,30,58,.06);transition:transform .18s ease,box-shadow .18s ease}
.post:hover{transform:translateY(-3px);box-shadow:0 14px 34px rgba(11,30,58,.12)}
.post.featured{border:1.5px solid #cfdff2}
.post .thumb{display:block;position:relative;flex:none}
.post .thumb img{width:100%;height:210px;object-fit:cover;display:block}
.post .thumb .play{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.post .thumb .play span{width:56px;height:56px;border-radius:50%;background:rgba(11,30,58,.82);color:#fff;display:flex;align-items:center;justify-content:center;font-size:20px;padding-left:4px}
.post .body{padding:22px 24px 24px;display:flex;flex-direction:column;gap:9px}
.post h3{font-family:var(--serif);font-size:23px;line-height:1.25;color:var(--navy)}
.post h3 a{color:var(--navy)}
.post h3 a:hover{color:var(--blue);text-decoration:none}
.post .date{font-size:13px;letter-spacing:1.6px;text-transform:uppercase;color:var(--red);font-weight:700}
.post.featured h3{font-size:clamp(24px,4vw,31px)}
.meta{font-size:13.5px;color:var(--muted)}
.badge{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.8px;text-transform:uppercase;background:var(--blue-soft);color:var(--blue);border-radius:6px;padding:4px 9px}
.excerpt{font-size:15.5px;color:#3c4c63;line-height:1.65}
.readmore{margin-top:4px;font-weight:700;font-size:15px}
@media(min-width:720px){
  .post{flex-direction:row}
  .post .thumb{width:300px;flex:none}
  .post .thumb img{height:100%;min-height:200px}
  .post.featured .thumb{width:380px}
}
.pager{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:26px;flex-wrap:wrap}
.pager button{border:1.5px solid var(--line);background:#fff;color:var(--navy);border-radius:10px;padding:9px 14px;font-size:14px;font-weight:700;cursor:pointer;font-family:var(--sans)}
.pager button:hover:not(:disabled){border-color:var(--blue);color:var(--blue)}
.pager button.active{background:var(--navy);color:#fff;border-color:var(--navy)}
.pager button:disabled{opacity:.4;cursor:default}
.pager .showing{width:100%;text-align:center;font-size:13.5px;color:var(--muted);margin-top:4px}
footer{background:var(--navy);color:#aebfd6;padding:34px 0;font-size:14px;margin-top:26px}
footer .wrap{display:flex;flex-direction:column;gap:6px}
footer b{color:#fff;font-family:var(--serif);font-size:17px}
.rules ol{margin:12px 0 0 20px;display:grid;gap:9px}
.video{position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:18px;background:#000;margin:20px 0;box-shadow:0 10px 30px rgba(11,30,58,.18)}
.video iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0}
.detail-date{font-size:13.5px;letter-spacing:2px;text-transform:uppercase;color:var(--red);font-weight:800;margin-top:12px}
.detail h1{font-family:var(--serif);font-size:clamp(26px,5vw,38px);line-height:1.2;color:var(--navy);margin-top:8px}
.kv{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14.5px;color:var(--muted);margin-top:12px}
.kv b{color:var(--ink)}
.points{margin:14px 0 0 2px;display:grid;gap:12px;list-style:none;counter-reset:pt}
.points li{counter-increment:pt;position:relative;padding-left:44px;font-size:16px;line-height:1.6}
.points li::before{content:counter(pt,decimal-leading-zero);position:absolute;left:0;top:1px;font-family:var(--serif);font-weight:700;font-size:15px;color:var(--red);background:#fdecec;border-radius:8px;padding:2px 7px}
blockquote{border-left:4px solid var(--red);background:#fdf1f1;border-radius:0 12px 12px 0;padding:14px 18px;margin:12px 0;font-family:var(--serif);font-style:italic;font-size:17px;color:#5b2a2c}
.transcript p{margin:0 0 14px;font-size:16px;line-height:1.75;color:#2c3a4f}
.note{background:#eef4fb;border:1px solid #cfe0f2;border-radius:12px;padding:14px 16px;font-size:14px;color:#44586f;margin-top:18px}
.navlinks{display:flex;justify-content:space-between;gap:12px;margin-top:28px;flex-wrap:wrap}
.navlinks a{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:12px 16px;font-weight:700;color:var(--navy);max-width:48%}
.navlinks a:hover{border-color:var(--blue);color:var(--blue);text-decoration:none}
.empty{text-align:center;padding:44px 20px;color:var(--muted)}
.empty h3{font-family:var(--serif);font-size:24px;color:var(--navy);margin-bottom:8px}
"""

def page_shell(title, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — Pneuma DomainTV Transcripts</title>
<meta name="description" content="Full transcriptions of Apostle Borngreat Clement's messages on Pneuma DomainTV — the preaching, transcribed.">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap"><div class="logo">PNEUMA DOMAIN<span>TV</span><small>Transcripts</small></div><nav><a href="/">Messages</a><a href="/about.html">How it works</a><a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener">YouTube ↗</a></nav></div></header>
{body}
<footer><div class="wrap"><b>Pneuma DomainTV · Transcripts</b><span>Messages of Apostle Borngreat Clement · Pneuma Domain Ministry, Nsukka</span><span>The preaching only — opening prayers, praises and worship are skipped. Only transcribed messages appear here.</span></div></footer>
</body>
</html>"""

RULES_HTML = """
<ol>
<li><strong>Oldest first.</strong> We start from the very first video on the channel and work forward in order.</li>
<li><strong>Only videos over 1 hour.</strong> Any video of 1 hour or less is skipped — including 40 Days Gymtonguing prayer videos under 1 hour.</li>
<li><strong>What is included:</strong> Healing &amp; Prophetic meetings, Higher Realm Apostolic Network (HIRAN), Sunday services, IGC / Gym-Tonguing Conference messages over 1 hour, Monday services, and any other teaching video over 1 hour.</li>
<li><strong>Preaching only.</strong> When watching, we skip opening prayers, praises and worship and go straight to when Apostle Borngreat starts preaching / teaching. We stop when the teaching ends, then move to the next video.</li>
<li><strong>Full transcription, then notable points.</strong> Each message is transcribed in full, then the notable points are drawn out of the transcription.</li>
<li><strong>On each message page:</strong> the embedded YouTube video first, then Notable Points, then the Full Transcription.</li>
<li><strong>Batches of 10</strong> — 10 in the morning, 10 in the afternoon, 10 in the evening.</li>
<li><strong>Only transcribed messages are published.</strong> A message appears on this site only once its transcription is ready — never before.</li>
</ol>
"""

# ---------- index.html ----------
cats = sorted(set(e["category"] for e in messages))
chips = "".join(
    f'<button class="chip" data-cat="{html.escape(c)}">{html.escape(c)}</button>' for c in cats
)
index_body = f"""
<div class="hero"><div class="wrap">
<div class="eyebrow">Pneuma DomainTV · Transcripts</div>
<h1>Messages of <em>Apostle Borngreat Clement</em></h1>
<p class="sub">The preaching, transcribed in full — starting from the very first message on the channel. Read it, search it, and keep the Word with you.</p>
<div class="count-pill"><span class="dot"></span><span><b>{len(messages)}</b> &nbsp;message{'s' if len(messages) != 1 else ''} transcribed</span></div>
</div></div>
<section><div class="wrap">
<div class="card controls">
<input type="search" id="q" placeholder="Search messages by title…" aria-label="Search messages">
<div class="chips" id="cats"><button class="chip active" data-cat="">All categories</button>{chips}</div>
<div class="row" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><label class="muted" for="sort">Sort</label><select id="sort" style="padding:9px 10px;border:1.5px solid var(--line);border-radius:9px;font-size:14px;background:#fff"><option value="oldest">Oldest first</option><option value="newest">Newest first</option><option value="longest">Longest first</option></select><span id="count"></span></div>
</div>
<div class="bloglist" id="list"></div>
<div class="pager" id="pager"></div>
<p class="muted" id="empty" style="display:none;margin-top:16px">No messages match that search.</p>
</div></section>
<section><div class="wrap"><div class="card"><h2>How this archive works</h2>{RULES_HTML}<p style="margin-top:14px"><a href="/about.html">Read the full rules →</a></p></div></div></section>
<script>
let DATA=[], cat="", sort="oldest", page=1; const PER=10;
const list=document.getElementById("list"), countEl=document.getElementById("count"), emptyEl=document.getElementById("empty"), pager=document.getElementById("pager");
function fmt(s){{const h=Math.floor(s/3600),m=Math.floor(s%3600/60);return h?h+"h "+String(m).padStart(2,"0")+"m":m+" min";}}
function filtered(){{
  const q=document.getElementById("q").value.toLowerCase();
  let rows=DATA.filter(m=>(!cat||m.category===cat)&&(!q||m.title.toLowerCase().includes(q)||m.excerpt.toLowerCase().includes(q)));
  if(sort==="newest")rows=[...rows].reverse();
  if(sort==="longest")rows=[...rows].sort((a,b)=>b.duration_sec-a.duration_sec);
  return rows;
}}
function card(m,i){{
  return `<article class="post${{i===0&&page===1?" featured":""}}"><a class="thumb" href="${{m.detail_page}}"><img src="${{m.thumbnail}}" alt="" loading="lazy"><span class="play"><span>▶</span></span></a><div class="body"><span class="badge">${{m.category}}</span><h3><a href="${{m.detail_page}}">${{m.title}}</a></h3><div class="date">${{m.date_display}}</div><div class="meta">${{m.speaker}} · ${{fmt(m.duration_sec)}}</div><p class="excerpt">${{m.excerpt}}</p><a class="readmore" href="${{m.detail_page}}">Read message →</a></div></article>`;
}}
function render(){{
  const rows=filtered();
  const pages=Math.max(1,Math.ceil(rows.length/PER));
  if(page>pages)page=pages;
  const start=(page-1)*PER, slice=rows.slice(start,start+PER);
  countEl.textContent="Showing "+(rows.length?start+1:0)+"–"+Math.min(start+PER,rows.length)+" of "+rows.length+" messages";
  emptyEl.style.display=rows.length?"none":"block";
  list.innerHTML=slice.map((m,i)=>card(m,i)).join("");
  let nums=""; for(let p=1;p<=pages;p++){{nums+=`<button class="${{p===page?"active":""}}" data-p="${{p}}">${{p}}</button>`;}}
  pager.innerHTML=`<button data-p="prev" ${{page===1?"disabled":""}}>← Prev</button>${{nums}}<button data-p="next" ${{page===pages?"disabled":""}}>Next →</button><div class="showing">Page ${{page}} of ${{pages}}</div>`;
  pager.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{{
    const v=b.dataset.p;
    if(v==="prev")page=Math.max(1,page-1); else if(v==="next")page=Math.min(pages,page+1); else page=parseInt(v,10);
    render(); window.scrollTo({{top:document.getElementById("list").offsetTop-90,behavior:"smooth"}});
  }}));
}}
document.getElementById("q").addEventListener("input",()=>{{page=1;render();}});
document.getElementById("sort").addEventListener("change",e=>{{sort=e.target.value;page=1;render();}});
document.querySelectorAll("#cats .chip").forEach(b=>b.addEventListener("click",()=>{{document.querySelectorAll("#cats .chip").forEach(x=>x.classList.remove("active"));b.classList.add("active");cat=b.dataset.cat;page=1;render();}}));
fetch("/messages.json").then(r=>r.json()).then(d=>{{DATA=d.messages;render();}}).catch(()=>{{countEl.textContent="Could not load messages.json";}});
</script>
"""
with open(os.path.join(DIST, "index.html"), "w") as f:
    f.write(page_shell("Messages of Apostle Borngreat Clement", index_body))

# ---------- about.html ----------
about_body = f"""
<section><div class="wrap"><div class="card">
<h1 style="font-family:var(--serif);color:var(--navy);font-size:30px">How this archive works</h1>
<p class="muted" style="margin-top:8px">Pneuma DomainTV (@pneumadomaintv) · {len(messages)} message{'s' if len(messages) != 1 else ''} transcribed so far</p>
{RULES_HTML}
<div class="note"><strong>Transcription note:</strong> messages are transcribed from the video's auto-captions and then intelligently proofread and corrected sentence by sentence — auto-captions often mis-hear the preacher. A few words may still be unclear; those are marked [unclear]. Nothing is invented.</div>
<p style="margin-top:16px"><a href="/">← Back to all messages</a></p>
</div></div></section>
"""
with open(os.path.join(DIST, "about.html"), "w") as f:
    f.write(page_shell("How this archive works", about_body))

# ---------- detail pages (transcribed only) ----------
for idx, e in enumerate(messages):
    prev_e = messages[idx - 1] if idx > 0 else None
    next_e = messages[idx + 1] if idx + 1 < len(messages) else None
    prev_link = f'<a href="/{prev_e["_file"]}">← {html.escape(prev_e["display_title"])}</a>' if prev_e else "<span></span>"
    next_link = f'<a href="/{next_e["_file"]}">{html.escape(next_e["display_title"])} →</a>' if next_e else "<span></span>"
    points_html = "".join(f"<li>{html.escape(p)}</li>" for p in e["_points"])
    quotes_html = "".join(f"<blockquote>“{html.escape(q)}”</blockquote>" for q in e["_quotes"])
    scripture_html = ("<h3 style=\"margin-top:18px\">Scripture references</h3><ul class=\"scripture\">" + "".join(f"<li>{html.escape(s)}</li>" for s in e["_scripture"]) + "</ul>") if e["_scripture"] else ""
    paras_html = "".join(f"<p>{html.escape(p)}</p>" for p in e["_paras"])
    body = f"""
<section><div class="wrap">
<div class="card detail">
<div class="row" style="display:flex;gap:8px;flex-wrap:wrap"><span class="badge">{html.escape(e['category'])}</span><span class="badge" style="background:#fdecec;color:var(--red)">Message #{e['queue_no']}</span></div>
<h1>{html.escape(e['display_title'])}</h1>
<div class="detail-date">{fmt_date(e['upload_date'])}</div>
<div class="kv"><span>Preacher: <b>{html.escape(e['speaker'])}</b></span><span>Message length: <b>{fmt_dur(e['duration_sec'])}</b></span><span>Preaching: <b>{e['preaching_start']} – {e['preaching_end']}</b></span></div>
<p style="margin-top:10px"><a href="{e['youtube_url']}" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>
<div class="video"><iframe src="https://www.youtube.com/embed/{e['video_id']}" title="{html.escape(e['display_title'])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>
<h2>Notable Points</h2>
<ol class="points">{points_html}</ol>
{scripture_html}
{quotes_html}
<h2 style="margin-top:28px">Full Transcription</h2>
<div class="transcript">{paras_html}</div>
<div class="note">Transcribed from the video's auto-captions, then intelligently proofread and corrected sentence by sentence. Preaching only — opening prayers, praises and worship were skipped. Words that could not be recovered are marked [unclear].</div>
<div class="navlinks">{prev_link}{next_link}</div>
<p style="margin-top:18px"><a href="/">← Back to all messages</a></p>
</div></div></section>
"""
    with open(os.path.join(DIST, e["_file"]), "w") as f:
        f.write(page_shell(e["display_title"], body))

print(f"built {len(messages)} transcribed messages; dist files:", sorted(os.listdir(DIST)))
for e in messages:
    print(e["queue_no"], e["upload_date"], e["_file"], len(e["_paras"]), "paras,", len(e["_points"]), "points")
