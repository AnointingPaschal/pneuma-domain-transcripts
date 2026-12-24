#!/usr/bin/env python3
"""Parallel-blob variant of cleanup_push.py for large pushes.
Usage: push_parallel.py "commit message" filelist.txt
filelist.txt: one repo-relative path per line. Deletes: prefix line with "- ".
Builds nested subtrees for dist/messages, dist/assets, dist/assets/thumbs,
transcripts subdirs are flat-listed (few)."""
import base64, json, sys, urllib.request, urllib.error, pathlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

OWNER, REPO = "AnointingPaschal", "pneuma-domain-transcripts"
ROOT = pathlib.Path(__file__).resolve().parent.parent

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def call(path, method="GET", data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=body, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if body: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com", "github.com"])
    opener = urllib.request.build_opener(urllib.request.ProxyHandler(), NoRedirect())
    with opener.open(req, timeout=120) as r:
        return r.status, read_json_response(r)

def blob(f):
    content = (ROOT / f).read_bytes()
    _, b = call(f"/repos/{OWNER}/{REPO}/git/blobs", "POST",
                {"content": base64.b64encode(content).decode(), "encoding": "base64"})
    return f, b["sha"]

def main():
    msg = sys.argv[1]
    lines = [l.strip() for l in open(sys.argv[2]) if l.strip()]
    files = [l for l in lines if not l.startswith("- ")]
    deletes = [l[2:] for l in lines if l.startswith("- ")]
    print(f"{len(files)} files, {len(deletes)} deletes")
    import os
    cache = pathlib.Path(__file__).parent / "blob-shas.json"
    raw = json.load(open(cache)) if cache.exists() else {}
    import hashlib
    key = {f: f + "@" + hashlib.md5((ROOT / f).read_bytes()).hexdigest() for f in files}
    shas = {f: raw[key[f]] for f in files if key[f] in raw}
    todo = [f for f in files if f not in shas]
    print(f"{len(todo)} blobs to upload, {len(files)-len(todo)} cached")
    if todo:
        with ThreadPoolExecutor(max_workers=6) as ex:
            shas.update(dict(ex.map(blob, todo)))
        raw.update({key[f]: shas[f] for f in files})
        json.dump(raw, open(cache, "w"))
    print("blobs done")
    for attempt in range(3):
        _, ref = call(f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
        head = ref["object"]["sha"]
        _, commit = call(f"/repos/{OWNER}/{REPO}/git/commits/{head}")
        base_tree = commit["tree"]["sha"]
        # group by first two path components for big dirs
        groups, flat = {}, []
        for f in files:
            parts = f.split("/")
            if len(parts) >= 3 and parts[:2] == ["dist", "messages"]:
                groups.setdefault("dist/messages", []).append(f)
            else:
                flat.append(f)
        tree = [{"path": f, "mode": "100644", "type": "blob", "sha": shas[f]} for f in flat]
        for prefix, fs in groups.items():
            entries = []
            for f in fs:
                rel = f[len(prefix) + 1:]
                if "/" in rel:  # deeper nesting, e.g. dist/assets/thumbs/x.jpg
                    sub, name = rel.rsplit("/", 1)
                    entries.append((sub, name, f))
                else:
                    entries.append(("", rel, f))
            subtrees = {}
            for sub, name, f in entries:
                if sub:
                    subtrees.setdefault(sub, []).append({"path": name, "mode": "100644", "type": "blob", "sha": shas[f]})
            tree_entries = [{"path": name, "mode": "100644", "type": "blob", "sha": shas[f]}
                            for sub, name, f in entries if not sub]
            for sub, ents in subtrees.items():
                _, st = call(f"/repos/{OWNER}/{REPO}/git/trees", "POST", {"tree": ents})
                tree_entries.append({"path": sub, "mode": "040000", "type": "tree", "sha": st["sha"]})
            # CRITICAL (2026-12-24 outage): a subtree created without base_tree
            # REPLACES that directory entirely. Trimmed filelists on
            # 2026-12-21/22 (3 then 2 dist/messages files) wiped all other
            # message pages from the repo -> sitewide 404s. Always seed the
            # chunk chain with the EXISTING subtree sha from the base commit
            # so untouched files in the directory are preserved.
            existing_sha = None
            walk_sha = base_tree
            for part in prefix.split("/"):
                _, walk = call(f"/repos/{OWNER}/{REPO}/git/trees/{walk_sha}")
                match = [e for e in walk.get("tree", []) if e["path"] == part and e["type"] == "tree"]
                if not match:
                    walk_sha = None
                    break
                walk_sha = match[0]["sha"]
            existing_sha = walk_sha
            print(prefix, "existing subtree", (existing_sha or "none")[:8],
                  "entries in this push", len(tree_entries))
            # chunk large subtrees (780-entry tree got HTTP 502): chain via base_tree
            st = None
            for i in range(0, len(tree_entries), 150):
                payload = {"tree": tree_entries[i:i+150]}
                if st: payload["base_tree"] = st["sha"]
                elif existing_sha: payload["base_tree"] = existing_sha
                _, st = call(f"/repos/{OWNER}/{REPO}/git/trees", "POST", payload)
                print(prefix, "tree chunk", i, st["sha"][:8])
            tree.append({"path": prefix, "mode": "040000", "type": "tree", "sha": st["sha"]})
        for d in deletes:
            tree.append({"path": d, "mode": "100644", "type": "blob", "sha": None})
        _, new_tree = call(f"/repos/{OWNER}/{REPO}/git/trees", "POST",
                           {"base_tree": base_tree, "tree": tree})
        _, new_commit = call(f"/repos/{OWNER}/{REPO}/git/commits", "POST",
                             {"message": msg, "tree": new_tree["sha"], "parents": [head]})
        _, ref2 = call(f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
        if ref2["object"]["sha"] != head:
            print(f"head moved {head} -> {ref2['object']['sha']}, retrying")
            continue
        try:
            call(f"/repos/{OWNER}/{REPO}/git/refs/heads/main", "PATCH",
                 {"sha": new_commit["sha"], "force": False})
        except urllib.error.HTTPError as e:
            print("update failed", e.code, e.read().decode()[:500]); continue
        print(json.dumps({"commit": new_commit["sha"], "parent": head, "files": len(files), "deletes": deletes}))
        return
    print("FAILED after retries"); sys.exit(1)

if __name__ == "__main__":
    main()
