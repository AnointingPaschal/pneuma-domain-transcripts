#!/usr/bin/env python3
"""Extract a UNIQUE thumbnail frame from inside each message's own video.

User instruction 2026-12-13: "Use different images from the videos for the
thumbnails. Let no post have the same image." Neighbouring uploads often share
one YouTube thumbnail (e.g. the whole "MIGHTY SUPPLY 2026" run), so every
message gets a frame grabbed from inside its teaching instead:
thumbs/queue-NNN.jpg (640px wide). site/build.py copies these into
dist/assets/thumbs/ and uses them everywhere a thumbnail is shown, falling
back to the YouTube thumbnail only when no local frame exists.

Timestamp: preaching_start + ~25% of the teaching, plus a per-queue offset
((queue_no * 7) % 11 minutes) so neighbouring messages differ; clamped inside
the teaching range. Missing/unparseable teaching times -> 40% of duration.

Resumable: existing thumbs are skipped. Failures are logged to
thumbs/failures.json and retried once after a pause. After extraction, md5
uniqueness is checked across all thumbs; a duplicate hash is re-extracted at
50%, then 75% of the teaching, until unique or attempts are exhausted.
A blocked video (YouTube bot-check / 429) is left without a thumb — never
fake an image; re-run this script later to fill it in.

Usage: python3 site/make_thumbs.py [--workers N] [--only 643,644]
Future batches: run this before python3 site/build.py so new messages get
their unique frame in the same publish.
"""
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
THUMBS = os.path.join(BASE, "thumbs")
MANIFEST = os.path.join(BASE, "transcribed.json")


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
    if only:
        messages = [m for m in messages if m["queue_no"] in only]
    by_q = {m["queue_no"]: m for m in messages}

    present = [m for m in messages if os.path.exists(thumb_path(m["queue_no"]))]
    todo = [m for m in messages if not os.path.exists(thumb_path(m["queue_no"]))]
    print(f"{len(messages)} messages: {len(present)} thumbs already present, "
          f"{len(todo)} to extract ({workers} workers)", flush=True)

    extracted, failed = [], {}
    if todo:
        done, failed = run_pass(todo, workers)
        extracted += done
        if failed:
            print(f"retrying {len(failed)} failures once after a 60s pause...", flush=True)
            time.sleep(60)
            done2, failed = run_pass([by_q[q] for q in sorted(failed)], workers)
            extracted += done2

    # ---- uniqueness: no two posts may share the same image ----
    def duplicates():
        seen, dups = {}, []
        for m in messages:
            p = thumb_path(m["queue_no"])
            if not os.path.exists(p):
                continue
            h = md5_of(p)
            if h in seen:
                dups.append(m["queue_no"])
            else:
                seen[h] = m["queue_no"]
        return dups

    resolved = 0
    for frac in (0.5, 0.75):
        dups = duplicates()
        if not dups:
            break
        print(f"{len(dups)} duplicate thumbs; re-extracting at {int(frac * 100)}% "
              f"of teaching: {sorted(dups)}", flush=True)
        before = set(dups)
        done, dup_failed = run_pass([by_q[q] for q in sorted(dups)], workers, frac=frac)
        resolved += len(before - set(duplicates()))
        failed.update(dup_failed)
    remaining_dups = duplicates()

    # failures.json reflects queues still missing a thumb
    missing = {str(m["queue_no"]): failed.get(m["queue_no"], "not attempted")
               for m in messages if not os.path.exists(thumb_path(m["queue_no"]))}
    json.dump(missing, open(os.path.join(THUMBS, "failures.json"), "w", encoding="utf-8"),
              indent=1)

    have = sum(1 for m in messages if os.path.exists(thumb_path(m["queue_no"])))
    print(f"SUMMARY extracted={len(extracted)} already_present={len(present)} "
          f"have_thumb={have}/{len(messages)} failed={len(missing)} "
          f"duplicates_resolved={resolved} duplicates_remaining={len(remaining_dups)}")
    if missing:
        print("missing queues:", ", ".join(sorted(missing, key=int)))
    if remaining_dups:
        print("still duplicate queues:", remaining_dups)


if __name__ == "__main__":
    main()
