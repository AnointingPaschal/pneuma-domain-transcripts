#!/usr/bin/env python3
"""Build the Pneuma DomainTV transcription archive static site into dist/."""
import html, json, os, re, shutil

BASE = os.path.expanduser("~/workspace/pneuma-transcripts")
DIST = os.path.join(BASE, "dist")
SRC = os.path.join(BASE, "site")
os.makedirs(DIST, exist_ok=True)
os.makedirs(os.path.join(DIST, "messages"), exist_ok=True)

q = json.load(open(os.path.join(BASE, "queue.json")))

# --- Repair a systematic parsing defect in queue.json ---
# uploads_raw.txt lines are: video_id|title|duration_sec (title may contain "|").
# queue.json was built by splitting on "|" naively, so 161 eligible entries have
# the title swallowed into video_id (up to the 2nd "|") and a truncated title.
# Durations all match the raw file, so repair by re-parsing the raw lines.
raw = {}
for line in open(os.path.join(BASE, "uploads_raw.txt")):
    line = line.rstrip("\n")
    if not line:
        continue
    vid, rest = line.split("|", 1)
    title, dur = rest.rsplit("|", 1)
    raw[vid] = (title.strip(), int(dur))

def recategorise(title):
    t = title.upper()
    if "GYMTONGUING CONFERENCE" in t or "INTERNATIONAL GYMTONGUING" in t:
        return "IGC"
    if "GYMTONGUING" in t:
        return "40 Days Gymtonguing Prayers"
    if "HEALING AND PROPHETIC" in t or "HEALING & PROPHETIC" in t or "PROPHETIC AND HEALING" in t:
        return "Healing & Prophetic"
    if "HIRAN" in t or "HIGHER REALM" in t:
        return "HIRAN"
    if "SUNDAY" in t:
        return "Sunday Service"
    if "MONDAY" in t:
        return "Monday Service"
    return "Teaching / Other"

repaired = 0
for e in q["eligible"] + q.get("skipped", []):
    if "|" in str(e.get("video_id", "")):
        vid = str(e["video_id"]).split("|")[0]
        title, dur = raw[vid]
        assert dur == e["duration_sec"], (e, dur)
        e["video_id"] = vid
        e["title"] = title
        e["youtube_url"] = "https://www.youtube.com/watch?v=" + vid
        e["category"] = recategorise(title)
        repaired += 1
print(f"repaired {repaired} mangled entries from uploads_raw.txt")
# sanity: every eligible video_id is now a clean 11-char YouTube id
bad_ids = [e for e in q["eligible"] if not re.fullmatch(r"[A-Za-z0-9_-]{11}", e["video_id"])]
assert not bad_ids, bad_ids
json.dump(q, open(os.path.join(BASE, "queue_repaired.json"), "w"), indent=2)

eligible = sorted(q["eligible"], key=lambda e: e["queue_no"])
TOTAL, ELIG, SKIP = q["total"], q["eligible_count"], q["skipped_count"]

def slugify(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    s = re.sub(r"-+", "-", s)
    return s[:60].strip("-") or "message"

def dur(sec):
    h, m = divmod(sec, 3600)
    mm, ss = divmod(m, 60)
    return f"{h}:{mm:02d}:{ss:02d}" if h else f"{mm}:{ss:02d}"

def speaker(e):
    if e["queue_no"] == 7:
        return "Pastor Mathias Okoh (Guest Minister)"
    return "Apostle Borngreat Clement"

# slug map for detail pages
for e in eligible:
    e["_slug"] = f"{e['queue_no']:03d}-{slugify(e['title'])}"
    e["_file"] = f"messages/{e['_slug']}.html"

# ---------- messages.json ----------
msgs = {
    "total_videos_found": TOTAL,
    "eligible_count": ELIG,
    "skipped_count": SKIP,
    "skipped_note": "500 videos skipped: under 1 hour, including 40 Days Gymtonguing Prayers videos under 1 hour.",
    "transcribed_count": 0,
    "messages": [
        {
            "queue_no": e["queue_no"],
            "video_id": e["video_id"],
            "title": e["title"],
            "category": e["category"],
            "duration_sec": e["duration_sec"],
            "youtube_url": e["youtube_url"],
            "status": "queued",
            "speaker": speaker(e),
            "detail_page": "/" + e["_file"],
        }
        for e in eligible
    ],
}
with open(os.path.join(DIST, "messages.json"), "w") as f:
    json.dump(msgs, f, indent=2)

CSS = """
:root{--navy:#0B1E3A;--blue:#2D72B7;--red:#E21D24;--ink:#16233a;--muted:#5b6b82;--line:#e3e9f2;--bg:#f4f7fb;--card:#ffffff}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
header.top{background:var(--navy);color:#fff;padding:14px 0;position:sticky;top:0;z-index:10}
header.top .wrap{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.logo{font-weight:800;font-size:18px;letter-spacing:.4px}
.logo span{color:#7db4e8}
header.top nav{margin-left:auto;display:flex;gap:18px;font-size:14px}
header.top nav a{color:#dbe7f5}
.hero{background:linear-gradient(135deg,#0B1E3A 0%,#123a6b 55%,#2D72B7 100%);color:#fff;padding:56px 0 48px}
.hero h1{font-size:clamp(28px,6vw,46px);line-height:1.12;font-weight:800;max-width:760px}
.hero h1 em{font-style:normal;color:#ff6b70}
.hero p.sub{margin-top:14px;font-size:17px;color:#d5e4f5;max-width:680px}
.stats{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:28px;max-width:760px}
@media(min-width:640px){.stats{grid-template-columns:repeat(4,1fr)}}
.stat{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);border-radius:14px;padding:16px}
.stat b{display:block;font-size:30px;line-height:1.1}
.stat span{font-size:13px;color:#cfe0f2}
.stat.red b{color:#ff8a8e}
section{padding:28px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
h2{font-size:22px;margin-bottom:10px;color:var(--navy)}
h3{font-size:17px;color:var(--navy)}
.muted{color:var(--muted);font-size:14px}
.controls{display:flex;flex-direction:column;gap:12px}
.controls input[type=search]{width:100%;padding:13px 14px;border:1.5px solid var(--line);border-radius:10px;font-size:16px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1.5px solid var(--blue);background:#fff;color:var(--blue);border-radius:999px;padding:7px 13px;font-size:13.5px;font-weight:600;cursor:pointer}
.chip.active{background:var(--blue);color:#fff}
.chip.red{border-color:var(--red);color:var(--red)}
.chip.red.active{background:var(--red);color:#fff}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
select{padding:9px 10px;border:1.5px solid var(--line);border-radius:9px;font-size:14px;background:#fff}
#count{font-size:14px;color:var(--muted)}
.grid{display:grid;gap:14px;margin-top:16px}
@media(min-width:700px){.grid{grid-template-columns:1fr 1fr}}
.msg{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:8px}
.msg h3{font-size:16.5px;line-height:1.35}
.msg h3 a{color:var(--navy)}
.msg h3 a:hover{color:var(--blue)}
.badge{display:inline-block;font-size:11.5px;font-weight:700;letter-spacing:.3px;text-transform:uppercase;background:#e8f1fa;color:var(--blue);border-radius:6px;padding:3px 8px}
.badge.red{background:#fde8e9;color:var(--red)}
.badge.grey{background:#eef1f5;color:var(--muted)}
.meta{font-size:13.5px;color:var(--muted)}
.status{font-size:12.5px;font-weight:700;color:#8a6d00;background:#fff3cd;border-radius:6px;padding:3px 8px;display:inline-block}
.status.queued{color:#7a5b00;background:#fff4c2}
.links{display:flex;gap:14px;font-size:14px;font-weight:600}
footer{background:var(--navy);color:#b9cbe0;padding:26px 0;font-size:14px;margin-top:20px}
footer a{color:#dbe7f5}
.rules ol{margin:10px 0 0 20px;display:grid;gap:8px}
.video{position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:14px;background:#000;margin:16px 0}
.video iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0}
.placeholder{background:#eef3fa;border:1.5px dashed #b9cbe0;border-radius:12px;padding:20px;color:var(--muted)}
.placeholder p{margin-top:6px}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:22px;flex-wrap:wrap}
.pager a{background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:11px 14px;font-weight:600;color:var(--navy)}
.pager a:hover{border-color:var(--blue);color:var(--blue);text-decoration:none}
.kv{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14.5px;color:var(--muted);margin-top:8px}
.kv b{color:var(--ink)}
.notice{background:#fff;border-left:4px solid var(--red);border-radius:10px;padding:14px 16px;margin-top:16px}
"""

def page_shell(title, body, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — Pneuma DomainTV Transcripts</title>
<meta name="description" content="Full transcriptions of Apostle Borngreat Clement's messages on Pneuma DomainTV, starting from the very first video.">
<style>{CSS}</style>
{extra_head}
</head>
<body>
<header class="top"><div class="wrap"><div class="logo">PNEUMA DOMAIN<span>TV</span> · TRANSCRIPTS</div><nav><a href="/">Home</a><a href="/about.html">How it works</a><a href="https://www.youtube.com/@pneumadomaintv" target="_blank" rel="noopener">YouTube ↗</a></nav></div></header>
{body}
<footer><div class="wrap">Pneuma DomainTV — Messages of Apostle Borngreat Clement · Pneuma Domain Ministry, Nsukka · Transcriptions are of the preaching/teaching only. Opening prayers, praises and worship are skipped, per the archive rules.</div></footer>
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
</ol>
"""

# ---------- index.html ----------
cats = sorted(set(e["category"] for e in eligible))
chips = "".join(
    f'<button class="chip" data-cat="{html.escape(c)}">{html.escape(c)}</button>' for c in cats
)
index_body = f"""
<div class="hero"><div class="wrap">
<h1>Pneuma DomainTV — Messages of <em>Apostle Borngreat Clement</em></h1>
<p class="sub">Full transcriptions, starting from the very first video. The preaching only — opening prayers, praises and worship are skipped.</p>
<div class="stats">
<div class="stat"><b>{TOTAL:,}</b><span>videos found on the channel</span></div>
<div class="stat"><b>{ELIG}</b><span>to transcribe (over 1 hour)</span></div>
<div class="stat"><b>{SKIP}</b><span>skipped (under 1 hour)</span></div>
<div class="stat red"><b>0</b><span>transcribed yet</span></div>
</div></div></div>
<section><div class="wrap">
<div class="card controls">
<input type="search" id="q" placeholder="Search messages by title…" aria-label="Search messages">
<div class="chips" id="cats"><button class="chip active" data-cat="">All categories</button>{chips}</div>
<div class="row">
<button class="chip red active" data-status="">All statuses</button>
<button class="chip red" data-status="queued">Queued</button>
<button class="chip red" data-status="transcribed">Transcribed</button>
<label class="muted" for="sort">Sort</label>
<select id="sort"><option value="oldest">Oldest first (queue order)</option><option value="newest">Newest first</option><option value="longest">Longest first</option><option value="shortest">Shortest first</option></select>
<span id="count"></span>
</div></div>
<div class="grid" id="list"></div>
<p class="muted" id="empty" style="display:none;margin-top:16px">No messages match that search.</p>
</div></section>
<section><div class="wrap"><div class="card rules"><h2>How this archive works</h2>{RULES_HTML}<p style="margin-top:12px"><a href="/about.html">Read the full rules →</a></p></div></div></section>
<script>
let DATA=[], cat="", status="", sort="oldest";
const list=document.getElementById("list"), countEl=document.getElementById("count"), emptyEl=document.getElementById("empty");
function fmt(s){{const h=Math.floor(s/3600),m=Math.floor(s%3600/60);return h?h+"h "+m+"m":m+" min";}}
function render(){{
  const q=document.getElementById("q").value.toLowerCase();
  let rows=DATA.filter(m=>(!cat||m.category===cat)&&(!status||m.status===status)&&(!q||m.title.toLowerCase().includes(q)));
  if(sort==="newest")rows=[...rows].reverse();
  if(sort==="longest")rows=[...rows].sort((a,b)=>b.duration_sec-a.duration_sec);
  if(sort==="shortest")rows=[...rows].sort((a,b)=>a.duration_sec-b.duration_sec);
  countEl.textContent=rows.length+" of "+DATA.length+" messages";
  emptyEl.style.display=rows.length?"none":"block";
  list.innerHTML=rows.map(m=>`<article class="msg"><div class="row"><span class="badge">#${{m.queue_no}}</span><span class="badge ${{m.category.includes("Healing")?"red":""}}">${{m.category}}</span><span class="status ${{m.status}}">${{m.status==="queued"?"Queued":"Transcribed"}}</span></div><h3><a href="${{m.detail_page}}">${{m.title}}</a></h3><div class="meta">${{m.speaker}} · ${{fmt(m.duration_sec)}}</div><div class="links"><a href="${{m.detail_page}}">Read message →</a><a href="${{m.youtube_url}}" target="_blank" rel="noopener">Watch on YouTube ↗</a></div></article>`).join("");
}}
document.getElementById("q").addEventListener("input",render);
document.getElementById("sort").addEventListener("change",e=>{{sort=e.target.value;render();}});
document.querySelectorAll("#cats .chip").forEach(b=>b.addEventListener("click",()=>{{document.querySelectorAll("#cats .chip").forEach(x=>x.classList.remove("active"));b.classList.add("active");cat=b.dataset.cat;render();}}));
document.querySelectorAll("[data-status]").forEach(b=>b.addEventListener("click",()=>{{document.querySelectorAll("[data-status]").forEach(x=>x.classList.remove("active"));b.classList.add("active");status=b.dataset.status;render();}}));
fetch("/messages.json").then(r=>r.json()).then(d=>{{DATA=d.messages;render();}}).catch(()=>{{countEl.textContent="Could not load messages.json";}});
</script>
"""
with open(os.path.join(DIST, "index.html"), "w") as f:
    f.write(page_shell("Messages of Apostle Borngreat Clement", index_body))

# ---------- about.html ----------
about_body = f"""
<section><div class="wrap"><div class="card rules">
<h1 style="color:var(--navy);font-size:28px">How this archive works</h1>
<p class="muted" style="margin-top:8px">Pneuma DomainTV (@pneumadomaintv) · {TOTAL:,} videos found · {ELIG} to transcribe · {SKIP} skipped · 0 transcribed yet</p>
{RULES_HTML}
<div class="notice"><strong>Progress:</strong> transcription runs in batches of 10 — 10 in the morning, 10 in the afternoon, 10 in the evening. Every message page shows its embedded video first, then Notable Points, then the Full Transcription. Pages marked “Queued” have not been transcribed yet; nothing here is presented as transcribed until it is.</div>
<p style="margin-top:14px"><a href="/">← Back to all messages</a></p>
</div></div></section>
"""
with open(os.path.join(DIST, "about.html"), "w") as f:
    f.write(page_shell("How this archive works", about_body))

# ---------- detail pages (Queue 1-10) ----------
by_no = {e["queue_no"]: e for e in eligible}
for n in range(1, 11):
    e = by_no[n]
    prev_e = by_no.get(n - 1)
    next_e = by_no.get(n + 1)
    prev_link = f'<a href="/{prev_e["_file"]}">← #{prev_e["queue_no"]} {html.escape(prev_e["title"][:60])}</a>' if prev_e else "<span></span>"
    next_link = f'<a href="/{next_e["_file"]}">#{next_e["queue_no"]} {html.escape(next_e["title"][:60])} →</a>' if next_e else "<span></span>"
    body = f"""
<section><div class="wrap">
<div class="card">
<div class="row"><span class="badge">#{e['queue_no']} of {ELIG}</span><span class="badge {'red' if 'Healing' in e['category'] else ''}">{html.escape(e['category'])}</span><span class="status queued">Queued</span></div>
<h1 style="color:var(--navy);font-size:clamp(22px,5vw,32px);line-height:1.2;margin-top:10px">{html.escape(e['title'])}</h1>
<div class="kv"><span>Speaker: <b>{html.escape(speaker(e))}</b></span><span>Duration: <b>{dur(e['duration_sec'])}</b></span><span>Queue no.: <b>#{e['queue_no']}</b></span><span>Upload date: <b>to be confirmed</b></span></div>
<p style="margin-top:10px"><a href="{e['youtube_url']}" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>
<div class="video"><iframe src="https://www.youtube.com/embed/{e['video_id']}" title="{html.escape(e['title'])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>
<h2>Notable Points</h2>
<div class="placeholder"><strong>Transcription in progress</strong><p>Notable points will appear here once this message is transcribed.</p></div>
<h2 style="margin-top:22px">Full Transcription</h2>
<div class="placeholder"><strong>Full transcription coming in Batch 1</strong><p>The preaching only — opening prayers, praises and worship are skipped, per the archive rules.</p></div>
<div class="pager">{prev_link}{next_link}</div>
<p style="margin-top:16px"><a href="/">← Back to all messages</a></p>
</div></div></section>
"""
    with open(os.path.join(DIST, e["_file"]), "w") as f:
        f.write(page_shell(e["title"], body))

print("built:", len(os.listdir(DIST)), "top-level; messages pages:", len(os.listdir(os.path.join(DIST, 'messages'))))
for e in eligible[:10]:
    print(e["queue_no"], e["_file"])
