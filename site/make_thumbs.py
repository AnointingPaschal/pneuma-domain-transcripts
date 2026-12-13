#!/usr/bin/env python3
"""Thumbnails: keep the original YouTube thumbnail when it is correct.

User instructions 2026-12-13: "Use different images from the videos for the
thumbnails. Let no post have the same image." — corrected the same day:
"You'd have left the ones that correct thumbnails just like these above and
only change the ones with same thumbnails." / "Check other videos that have
correct thumbnails from YouTube."

So: a message whose YouTube thumbnail is unique keeps that original
thumbnail. ONLY a message whose YouTube thumbnail is the SAME image as
another message's (shared/duplicate, e.g. the "MIGHTY SUPPLY 2026" card),
or whose YouTube thumbnail is missing/a 120px placeholder, gets a unique
frame grabbed from inside its own teaching: thumbs/queue-NNN.jpg (640px).

This script, in order:
1. Refreshes thumbs/yt-thumb-hashes.json — md5 + size of
   https://i.ytimg.com/vi/<video_id>/hqdefault.jpg for every message
   (cached by video_id; only new/unresolved videos are fetched).
2. Writes thumbs/shared.json — queue numbers whose YouTube thumbnail is
   shared with another message. Missing/placeholder queues are reported
   separately and also need a frame. If a new message duplicates a
   previously unique thumbnail, BOTH queues land in shared.json and both
   get frames.
3. Extracts frames only for shared/missing queues lacking one
   (preaching_start + ~25% of the teaching, per-queue offset so neighbours
   differ; resumable; failures logged to thumbs/failures.json, retried
   once). Md5 uniqueness is checked across the local frames in use;
   duplicates are re-extracted at 50%, then 75% of the teaching.
A blocked video is left without a frame — never fake an image; re-run
later to fill it in. site/build.py uses the local frame only for
shared/missing queues and the original YouTube thumbnail everywhere else.

Usage: python3 site/make_thumbs.py [--workers N] [--only 643,644]
Future batches: run this before python3 site/build.py.
"""
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
THUMBS = os.path.join(BASE, "thumbs")
MANIFEST = os.path.join(BASE, "transcribed.json")
HASH_CACHE = os.path.join(THUMBS, "yt-thumb-hashes.json")
SHARED = os.path.join(THUMBS, "shared.json")


# ---------- YouTube thumbnail hashing ----------
def jpeg_size(data):
    """(width, height) from JPEG SOF marker, or (None, None)."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h = int.from_bytes(data[i + 5:i + 7], "big")
            w = int.from_bytes(data[i + 7:i + 9], "big")
            return w, h
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    return None, None


def fetch_yt_thumb(vid):
    url = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        return vid, {"status": "missing", "http": e.code}
    except Exception as e:
        return vid, {"status": "error", "error": f"{type(e).__name__}: {e}"[:200]}
    w, h = jpeg_size(data)
    if w is None:
        return vid, {"status": "error", "error": "unparseable image", "bytes": len(data)}
    info = {"md5": hashlib.md5(data).hexdigest(), "width": w, "height": h}
    info["status"] = "placeholder" if w <= 120 else "ok"
    return vid, info


def refresh_hashes(messages):
    cache = {}
    if os.path.exists(HASH_CACHE):
        try:
            cache = json.load(open(HASH_CACHE, encoding="utf-8"))
        except Exception:
            cache = {}
    todo = sorted({m["video_id"] for m in messages
                   if cache.get(m["video_id"], {}).get("status") != "ok"})
    if todo:
        print(f"fetching {len(todo)} YouTube thumbnails to hash...", flush=True)
        with cf.ThreadPoolExecutor(max_workers=8) as pool:
            for vid, info in pool.map(fetch_yt_thumb, todo):
                cache[vid] = info
        json.dump(cache, open(HASH_CACHE, "w", encoding="utf-8"),
                  indent=1, sort_keys=True)
    groups = defaultdict(list)
    missing = []
    for m in messages:
        info = cache.get(m["video_id"], {})
        if info.get("status") == "ok":
            groups[info["md5"]].append(m["queue_no"])
        else:
            missing.append(m["queue_no"])
    shared_groups = [sorted(qs) for qs in groups.values() if len(qs) >= 2]
    shared = sorted(q for qs in shared_groups for q in qs)
    json.dump(shared, open(SHARED, "w", encoding="utf-8"), indent=1)
    unique = sum(1 for qs in groups.values() if len(qs) == 1)
    print(f"checked {len(messages)} YouTube thumbnails: {unique} unique "
          f"(keep original), {len(shared)} shared across "
          f"{len(shared_groups)} groups (need frame), "
          f"{len(missing)} missing/placeholder (need frame)", flush=True)
    return shared, sorted(missing), len(shared_groups)


# ---------- frame extraction (shared/missing only) ----------
def parse_ts(v):
    try:
        parts = [int(p) for p in str(v).strip().split(":")]
    except (ValueError, AttributeError):
        return None
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    return None


def teaching_range(m):
    start, end = parse_ts(m.get("preaching_start")), parse_ts(m.get("preaching_end"))
    dur = m.get("duration_sec") or 0
    if start is None or end is None or end <= start:
        if dur > 0:
            return int(dur * 0.1), int(dur * 0.9)
        return 600, 3600
    return start, end


def frame_ts(m, frac):
    start, end = teaching_range(m)
    span = end - start
    ts = start + span * frac + ((m["queue_no"] * 7) % 11) * 60
    lo = start + min(30, span * 0.05)
    hi = end - min(30, span * 0.05)
    return max(lo, min(hi, ts))


def thumb_path(queue_no):
    return os.path.join(THUMBS, f"queue-{queue_no:03d}.jpg")


def extract(m, frac=0.25):
    """Grab one frame. Returns (queue_no, ok, error)."""
    q = m["queue_no"]
    out = thumb_path(q)
    tmp = out + f".tmp{os.getpid()}-{q}.jpg"
    ts = frame_ts(m, frac)
    try:
        url = subprocess.run(
            ["yt-dlp", "-q", "-g", "-f",
             "bv*[height<=480][ext=mp4][protocol=https]/b[height<=480][protocol=https]",
             f"https://www.youtube.com/watch?v={m['video_id']}"],
            capture_output=True, text=True, timeout=60)
        stream = url.stdout.strip().splitlines()[0] if url.stdout.strip() else ""
        if url.returncode != 0 or not stream:
            return q, False, (url.stderr or "yt-dlp: no stream URL").strip()[-300:]
        ff = subprocess.run(
            ["ffmpeg", "-v", "error", "-rw_timeout", "30000000",
             "-ss", str(int(ts)), "-i", stream,
             "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "4", tmp, "-y"],
            capture_output=True, text=True, timeout=90)
        if ff.returncode != 0 or not os.path.exists(tmp) or os.path.getsize(tmp) < 3000:
            return q, False, (ff.stderr or "ffmpeg: no frame").strip()[-300:]
        os.replace(tmp, out)
        return q, True, ""
    except Exception as e:  # timeout, missing binary, ...
        return q, False, f"{type(e).__name__}: {e}"[:300]
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def run_pass(todo, workers, frac=0.25):
    done, failed = [], {}
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(extract, m, frac): m for m in todo}
        for i, fut in enumerate(cf.as_completed(futs), 1):
            q, ok, err = fut.result()
            if ok:
                done.append(q)
            else:
                failed[q] = err
            if i % 25 == 0 or i == len(todo):
                print(f"  {i}/{len(todo)} attempted, {len(done)} ok, {len(failed)} failed",
                      flush=True)
    return done, failed


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    workers = 4
    only = None
    args = sys.argv[1:]
    if "--workers" in args:
        workers = max(1, min(4, int(args[args.index("--workers") + 1])))
    if "--only" in args:
        only = {int(x) for x in args[args.index("--only") + 1].split(",") if x.strip()}

    os.makedirs(THUMBS, exist_ok=True)
    messages = json.load(open(MANIFEST, encoding="utf-8"))["messages"]
    by_q = {m["queue_no"]: m for m in messages}

    # 1-2. Which thumbnails are correct/unique, which are shared/missing?
    shared, missing, n_groups = refresh_hashes(messages)
    need_frame = sorted(set(shared) | set(missing))
    if only:
        need_frame = [q for q in need_frame if q in only]

    # 3. Frames only for shared/missing queues.
    present = [q for q in need_frame if os.path.exists(thumb_path(q))]
    todo = [by_q[q] for q in need_frame if not os.path.exists(thumb_path(q))]
    print(f"{len(need_frame)} queues need a frame: {len(present)} already "
          f"present, {len(todo)} to extract ({workers} workers)", flush=True)

    extracted, failed = [], {}
    if todo:
        done, failed = run_pass(todo, workers)
        extracted += done
        if failed:
            print(f"retrying {len(failed)} failures once after a 60s pause...", flush=True)
            time.sleep(60)
            done2, failed = run_pass([by_q[q] for q in sorted(failed)], workers)
            extracted += done2

    # ---- uniqueness among the local frames actually in use ----
    def duplicates():
        seen, dups = {}, []
        for q in need_frame:
            p = thumb_path(q)
            if not os.path.exists(p):
                continue
            h = md5_of(p)
            if h in seen:
                dups.append(q)
            else:
                seen[h] = q
        return dups

    resolved = 0
    for frac in (0.5, 0.75):
        dups = duplicates()
        if not dups:
            break
        print(f"{len(dups)} duplicate frames; re-extracting at {int(frac * 100)}% "
              f"of teaching: {sorted(dups)}", flush=True)
        before = set(dups)
        done, dup_failed = run_pass([by_q[q] for q in sorted(dups)], workers, frac=frac)
        resolved += len(before - set(duplicates()))
        failed.update(dup_failed)
    remaining_dups = duplicates()

    # failures.json reflects need-frame queues still missing a frame
    still_missing = {str(q): failed.get(q, "not attempted")
                     for q in need_frame if not os.path.exists(thumb_path(q))}
    json.dump(still_missing, open(os.path.join(THUMBS, "failures.json"), "w",
                                  encoding="utf-8"), indent=1)

    have = sum(1 for q in need_frame if os.path.exists(thumb_path(q)))
    print(f"SUMMARY checked={len(messages)} shared={len(shared)} "
          f"shared_groups={n_groups} yt_missing={len(missing)} "
          f"extracted={len(extracted)} already_present={len(present)} "
          f"have_frame={have}/{len(need_frame)} failed={len(still_missing)} "
          f"duplicates_resolved={resolved} duplicates_remaining={len(remaining_dups)}")
    if still_missing:
        print("queues still missing a frame:", ", ".join(sorted(still_missing, key=int)))
    if remaining_dups:
        print("still duplicate queues:", remaining_dups)


if __name__ == "__main__":
    main()
